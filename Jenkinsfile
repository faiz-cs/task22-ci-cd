
pipeline {
    agent any

    environment {
        DOCKER_IMAGE = 'faiz352/task22-flask-app'
        GITOPS_REPO = 'https://github.com/faiz-cs/task22-gitops.git'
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
                    env.IMAGE_TAG = sh(
                        script: 'git rev-parse --short HEAD',
                        returnStdout: true
                    ).trim()
                }

                sh '''
                    docker build \
                    -t $DOCKER_IMAGE:$IMAGE_TAG \
                    -f app/Dockerfile app
                '''
            }
        }

        stage('Push to Docker Hub') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-creds',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_TOKEN'
                )]) {
                    sh '''
                        set +x

                        echo "$DOCKER_TOKEN" | docker login \
                        -u "$DOCKER_USER" --password-stdin

                        docker push $DOCKER_IMAGE:$IMAGE_TAG

                        docker logout
                    '''
                }
            }
        }

        stage('Update GitOps Repository') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'github-gitops-creds',
                    usernameVariable: 'GIT_USERNAME',
                    passwordVariable: 'GIT_TOKEN'
                )]) {
                    sh '''
                        set +x
			rm -rf gitops

                        git clone --branch main \
                        $GITOPS_REPO gitops

                        cd gitops

                        sed -i "s|^[[:space:]]*image:.*|          image: $DOCKER_IMAGE:$IMAGE_TAG|" \
                        k8s/deployment.yaml

                        git config user.name "Jenkins"
                        git config user.email "jenkins@example.com"

                        if git diff --quiet -- k8s/deployment.yaml; then
                            echo "No GitOps changes required"
                        else
                            git add k8s/deployment.yaml

                            git commit -m "Update Flask image to $IMAGE_TAG"

                            cat > "$WORKSPACE/git-askpass.sh" <<'EOF'
#!/bin/sh
case "$1" in
    *Username*) printf '%s\\n' "$GIT_USERNAME" ;;
    *Password*) printf '%s\\n' "$GIT_TOKEN" ;;
esac
EOF

                            chmod 700 "$WORKSPACE/git-askpass.sh"

                            GIT_ASKPASS="$WORKSPACE/git-askpass.sh" \
                            GIT_TERMINAL_PROMPT=0 \
                            git push origin main

                            rm -f "$WORKSPACE/git-askpass.sh"
                        fi
                    '''
                }
            }
        }
    }
}
