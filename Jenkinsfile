
pipeline {
    agent any

    environment {
        DOCKERHUB_REPO = 'saurabhkumbhar7/hello-k8s'
        DOCKERHUB_CREDENTIALS = 'dockerhub-credentials'

        REMOTE_HOST = 'ubuntu@127.0.0.1'
        REMOTE_DIR = '/home/ubuntu/hello-k8s'
        SSH_KEY = '/var/lib/jenkins/.ssh/minikube_deploy'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                script {
                    def appImage = docker.build(
                        "${DOCKERHUB_REPO}:${BUILD_NUMBER}"
                    )
                    docker.build("${DOCKERHUB_REPO}:latest")
                }
            }
        }

        stage('Push to Docker Hub') {
            steps {
                script {
                    docker.withRegistry(
                        'https://index.docker.io/v1/',
                        DOCKERHUB_CREDENTIALS
                    ) {
                        docker.image("${DOCKERHUB_REPO}:${BUILD_NUMBER}").push()
                        docker.image("${DOCKERHUB_REPO}:latest").push()
                    }
                }
            }
        }

        stage('Upload Code to Server A') {
            steps {
                sh '''
                    set -e

                    ARCHIVE="hello-k8s-${BUILD_NUMBER}.tar.gz"

                    tar czf "$ARCHIVE" \
                        --exclude=.git \
                        --exclude=deploy.sh \
                        --exclude="$ARCHIVE" \
                        .

                    scp -i "$SSH_KEY" \
                        -o BatchMode=yes \
                        "$ARCHIVE" \
                        "$REMOTE_HOST:/tmp/$ARCHIVE"

                    ssh -i "$SSH_KEY" \
                        -o BatchMode=yes \
                        "$REMOTE_HOST" \
                        "tar -xzf /tmp/$ARCHIVE -C $REMOTE_DIR && rm -f /tmp/$ARCHIVE"

                    rm -f "$ARCHIVE"
                '''
            }
        }

        stage('Deploy to Minikube') {
            steps {
                sh '''
                    set -e

                    IMAGE="${DOCKERHUB_REPO}:${BUILD_NUMBER}"

                    ssh -i "$SSH_KEY" \
                        -o BatchMode=yes \
                        "$REMOTE_HOST" \
                        "bash $REMOTE_DIR/deploy.sh $IMAGE"
                '''
            }
        }
    }

    post {
        success {
            echo 'Application successfully deployed to Minikube!'
        }
        failure {
            echo 'Pipeline failed. Check the stage logs.'
        }
    }
}
