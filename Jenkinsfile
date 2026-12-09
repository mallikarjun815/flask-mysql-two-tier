pipeline {
    agent any
    stages {
        stage('check docker')
        {
            steps{
                sh 'docker --version'
            }
        }
        stage('Build your docker image')
        {
            steps{
                sh 'docker build -t flask-mysql-app:latest .'
            }
        }
        stage('Build Application') {
              steps {
                sh 'docker compose build'
            }
        }

        stage('Deploy Application') {
                 steps {
            sh 'docker compose up -d'
             }
        }
    }
}