node {
    def appFile = 'cargame.py'
    def distDir = 'dist'

    try {
        stage('Checkout') {
            echo 'Checking out Car-Game source code from GitHub...'
            checkout scm
        }

        stage('Build') {
            echo "Compiling ${appFile}..."
            sh "python3 -m py_compile ${appFile}"
        }

        stage('Test') {
            echo "Running syntax & file checks on ${appFile}..."
            sh """
                test -f ${appFile}
                python3 -c "import ast; ast.parse(open('${appFile}').read()); print('Syntax check passed!')"
            """
        }

        stage('Deploy') {
            echo 'Packaging Car-Game artifact...'
            sh """
                rm -rf ${distDir}
                mkdir -p ${distDir}
                cp ${appFile} README.md ${distDir}/
                tar -czf Car-Game-release.tar.gz -C ${distDir} .
            """
            archiveArtifacts artifacts: 'Car-Game-release.tar.gz', fingerprint: true
        }

        echo 'Scripted Pipeline for Car-Game executed successfully!'

    } catch (Exception e) {
        currentBuild.result = 'FAILURE'
        echo "Scripted Pipeline failed: ${e.message}"
