pipeline {

    agent any


    environment {

        GROQ_API_KEY = credentials('groq-api-key')

        LANGCHAIN_API_KEY = credentials('langsmith-api-key')

        LANGCHAIN_TRACING_V2 = 'true'

        LANGCHAIN_PROJECT = 'customer-support-bot'

    }


    stages {


        stage('Install Dependencies') {

            steps {

                sh '''

                echo "Creating Python virtual environment"

                python3 -m venv venv


                echo "Activating virtual environment"

                . venv/bin/activate


                echo "Upgrading pip"

                python -m pip install --upgrade pip


                echo "Installing dependencies"

                pip install -r requirements.txt

                '''

            }

        }



        stage('Run Tests') {

            steps {

                sh '''

                echo "Running LangGraph Tests"


                . venv/bin/activate


                export PYTHONPATH=$WORKSPACE


                python -m pytest -v tests/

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


        always {

            echo "Pipeline Execution Completed"

        }

    }

}