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
                    withCredentials([string(
                        credentialsId: 'mysql-root-password',
                        variable: 'DB_PASSWORD'
                    )]){
                        sh '''
                            cat > .env <<EOF
                            MYSQL_HOST=db
                            MYSQL_USER=root
                            MYSQL_PASSWORD=$DB_PASSWORD
                            MYSQL_DATABASE=flaskdb
                            EOF
                 '''

                    sh 'docker compose up -d'
                    }
             }
        }
    }
}