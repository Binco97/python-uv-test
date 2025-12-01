pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                cleanWs()     // Jenkins Workspace Cleanup Plugin
                //checkout scm
            }
        }
        
        stage('Pull Python Project') {
            steps {
                sh '''
                    rm -rf /tmp/python-uv-test
                    git clone https://github.com/Binco97/python-uv-test.git /tmp/python-uv-test
                '''
            }
        }

        stage('Test Project with uv') {
            steps {
                dir('/tmp/python-uv-test') {
                    sh '''
                        # Execute the Python project using uv
                        ls -la
                        uv sync --group dev
                        uv run pytest --cov=python_uv_test --cov-report=xml --cov-report=markdown --junit-xml=test-report.xml
                    '''
                }
            }
        }

    }
}
