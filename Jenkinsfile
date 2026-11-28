pipeline {

    agent any


    stages {


        stage('Install Dependencies') {

            steps {

                sh '''
                python3 -m venv venv
                . venv/bin/activate

                python -m pip install --upgrade pip

                pip install -r requirements.txt
                '''

            }

        }


        stage('Run Tests') {

            steps {

                sh '''
                . venv/bin/activate

                export PYTHONPATH="$WORKSPACE"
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

    }

}