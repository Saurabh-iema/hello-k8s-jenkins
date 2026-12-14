pipeline {
    agent any
    options {
        timestamps()
        disableConcurrentBuilds()
    }
    environment {
        // Replace YOUR_GITHUB_USERNAME with your lowercase GitHub username.
        IMAGE_NAME = 'ghcr.io/YOUR_GITHUB_USERNAME/hello-k8s'
        K8S_NAMESPACE = 'jenkins-deploy'
    }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Build image') {
            steps {
                sh 'docker build --pull -t ${IMAGE_NAME}:${BUILD_NUMBER} -t ${IMAGE_NAME}:latest .'
            }
        }
        stage('Push image to GHCR') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'ghcr-credentials',
                    usernameVariable: 'GHCR_USER',
                    passwordVariable: 'GHCR_TOKEN'
                )]) {
                    sh '''
                        set +x
                        echo "$GHCR_TOKEN" | docker login ghcr.io -u "$GHCR_USER" --password-stdin
                        docker push "${IMAGE_NAME}:${BUILD_NUMBER}"
                        docker push "${IMAGE_NAME}:latest"
                        docker logout ghcr.io
                    '''
                }
            }
        }
        stage('Deploy to Minikube') {
            steps {
                sh '''
                    kubectl apply -f k8s/namespace.yaml
                    kubectl apply -f k8s/deployment.yaml
                    kubectl apply -f k8s/service.yaml
                    kubectl set image deployment/hello-k8s hello-k8s="${IMAGE_NAME}:${BUILD_NUMBER}" -n "${K8S_NAMESPACE}"
                    kubectl rollout status deployment/hello-k8s -n "${K8S_NAMESPACE}" --timeout=180s
                '''
            }
        }
        stage('Verify') {
            steps {
                sh 'kubectl get pods,svc -n "${K8S_NAMESPACE}"'
            }
        }
    }
    post {
        always {
            sh 'docker image prune -f || true'
        }
    }
}
