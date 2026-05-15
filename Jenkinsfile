pipeline {
    agent any

    environment {
        IMAGE_NAME = "dragon-fire-app"
        DOCKER_REPO = "simbudevops7497/dragon-fire-app"
    }

    stages {

        stage('Clone Github Repository') {
            steps {
                git branch: 'main',
                changelog: false,
                poll: false,
                url: 'https://github.com/simbudevops/jenproject_1.git'

                sh 'pwd'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    pip3 install -r requirements.txt
                '''
            }
        }

        stage('Build') {
            steps {
                sh '''
                    python3 -m py_compile app.py
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    pytest
                '''
            }
        }

        stage('Maven Build') {
            steps {
                sh '''
                    mvn clean install
                '''
            }
        }

        stage('SonarQube Scan') {
            steps {
                withSonarQubeEnv('sonarqube') {
                    sh '''
                        sonar-scanner
                    '''
                }
            }
        }

        stage('Docker Tag & Push') {
            steps {

                withCredentials([
                    usernamePassword(
                        credentialsId: 'simbudevops7497',
                        passwordVariable: 'password',
                        usernameVariable: 'username'
                    )
                ]) {

                    sh '''
                        echo "$password" | docker login -u "$username" --password-stdin

                        docker build -t $DOCKER_REPO:latest .

                        docker push $DOCKER_REPO:latest
                    '''
                }
            }
        }

        stage('Deploy To Kubernetes') {
            steps {
                sh '''
                    kubectl apply -f kubernetes/deployment.yaml
                    kubectl apply -f kubernetes/service.yaml
                '''
            }
        }
    }
}
