pipeline {
    agent any

    environment {
        DOCKERHUB_REPO = 'saurabhkumbhar7/hello-k8s'
        DOCKERHUB_CREDENTIALS = 'dockerhub-credentials'
        K8S_NAMESPACE = 'hello-k8s'
        APP_NAME = 'hello-k8s'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Test') {
            steps {
                sh 'python3 -m compileall -q app.py'
            }
        }

        stage('Build image') {
            steps {
                script {
                    env.IMAGE_TAG = "${env.BUILD_NUMBER}"
                    def image = docker.build("${DOCKERHUB_REPO}:${IMAGE_TAG}")
                    docker.withRegistry('https://index.docker.io/v1/', DOCKERHUB_CREDENTIALS) {
                        image.push()
                        image.push('latest')
                    }
                }
            }
        }

        stage('Deploy to Minikube') {
            steps {
                sh '''
                    kubectl apply -f k8s/namespace.yaml
                    kubectl apply -f k8s/deployment.yaml
                    kubectl apply -f k8s/service.yaml
                    kubectl set image deployment/${APP_NAME} \
                      ${APP_NAME}=docker.io/${DOCKERHUB_REPO}:${IMAGE_TAG} \
                      --namespace=${K8S_NAMESPACE}
                    kubectl rollout status deployment/${APP_NAME} \
                      --namespace=${K8S_NAMESPACE} --timeout=180s
                '''
            }
        }
    }

    post {
        success {
            echo "Deployment successful: docker.io/${DOCKERHUB_REPO}:${IMAGE_TAG}"
        }
        failure {
            echo 'Pipeline failed. Review the stage logs above.'
        }
    }
}
