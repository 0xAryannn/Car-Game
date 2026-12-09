pipeline {
    agent any

    environment {
        APP_FILE = 'cargame.py'
        DIST_DIR = 'dist'
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out Car-Game source code from GitHub...'
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo "Compiling ${APP_FILE}..."
                sh "python3 -m py_compile ${APP_FILE}"
            }
        }

        stage('Test') {
            steps {
                echo "Running syntax & file checks on ${APP_FILE}..."
                sh """
                    test -f ${APP_FILE}
                    python3 -c "import ast; ast.parse(open('${APP_FILE}').read()); print('Syntax check passed!')"
                """
            }
        }

        stage('Deploy') {
            steps {
                echo 'Packaging Car-Game artifact...'
                sh """
                    rm -rf ${DIST_DIR}
                    mkdir -p ${DIST_DIR}
                    cp ${APP_FILE} README.md ${DIST_DIR}/
                    tar -czf Car-Game-release.tar.gz -C ${DIST_DIR} .
                """
                archiveArtifacts artifacts: 'Car-Game-release.tar.gz', fingerprint: true
            }
        }
    }

    post {
        success {
            echo 'Declarative Pipeline for Car-Game succeeded!'
        }
        failure {
            echo 'Declarative Pipeline for Car-Game failed!'
        }
    }
}
