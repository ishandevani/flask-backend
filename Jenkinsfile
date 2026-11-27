pipeline {
    agent any

    environment {
        APP_DIR = "/home/ubuntu/flask-backend"
        PM2_APP_NAME = "flask-app"
    }

    stages {
        stage('Pull Latest Code') {
            steps {
                sh """
                    sudo -u ubuntu git -C ${APP_DIR} pull origin main
                """
            }
        }

        stage('Install Dependencies') {
            steps {
                sh """
                    sudo -u ubuntu bash -c '
                        cd ${APP_DIR}
                        source venv/bin/activate
                        pip install -r requirements.txt
                    '
                """
            }
        }

        stage('Restart Backend Service') {
            steps {
                sh """
                    sudo -u ubuntu pm2 restart ${PM2_APP_NAME}
                """
            }
        }
    }
}
