pipeline {

    agent any


    stages {


        stage('Checkout') {

            steps {

                git 'https://github.com/<your-user>/langgraph_customer_bot.git'

            }

        }


        stage('Install Dependencies') {

            steps {

                sh '''

                python3 -m pip install -r requirements.txt

                '''

            }

        }


        stage('Run Tests') {

            steps {

                sh '''

                pytest tests/

                '''

            }

        }


        stage('Build Status') {

            steps {

                echo "LangGraph AI Bot Build Completed"

            }

        }

    }


    post {


        success {

            echo "✅ Pipeline Successful"

        }


        failure {

            echo "❌ Pipeline Failed"

        }

    }

}