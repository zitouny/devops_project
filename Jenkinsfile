// Jenkinsfile
pipeline {
    agent any

    environment {
        DOCKER_IMAGE_NAME = "devsec_web_image"
        DOCKER_CONTAINER_NAME = "devsec_web"
        // Ensure this name matches the network created by docker compose up
        NETWORK_NAME = "devops_project_devsecops-net" 
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Code checked out from SCM.'
            }
        }
        
        // Static Analysis: Find common security flaws in source code
        stage('Security Scan - Bandit (SAST)') {
            steps {
                script {
                    echo 'Running SAST with Bandit...'
                    sh 'bandit -r . -o bandit-report.txt || true' 
                    archiveArtifacts artifacts: 'bandit-report.txt', onlyIfSuccessful: true
                }
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image...'
                sh "docker build -t ${DOCKER_IMAGE_NAME} ."
            }
        }

        // Vulnerability Scan: Check dependencies, OS, and image layers
        stage('Security Scan - Trivy (Vulnerability)') {
            steps {
                echo 'Scanning Docker image with Trivy...'
                sh "trivy image --exit-code 0 --severity MEDIUM,HIGH,CRITICAL --format table ${DOCKER_IMAGE_NAME}"
            }
        }

        stage('Deploy') {
            steps {
                echo 'Stopping and removing old container for re-deployment...'
                // Stop the container started by the last pipeline run
                sh "docker stop ${DOCKER_CONTAINER_NAME} || true"
                sh "docker rm ${DOCKER_CONTAINER_NAME} || true"

                echo 'Deploying new container...'
                // Run the new container, connecting it to the monitoring network
                sh "docker run -d --name ${DOCKER_CONTAINER_NAME} -p 5000:5000 -v \$(pwd)/instance:/app/instance --network ${NETWORK_NAME} ${DOCKER_IMAGE_NAME}"
                echo 'Deployment complete. App available at http://localhost:5000'
            }
        }
    }

    post {
        always {
            cleanWs()
        }
        success {
            echo 'Pipeline finished successfully!'
        }
        failure {
            echo 'Pipeline failed. Check logs for security findings or build errors.'
        }
    }
}
stages {
        stage('Checkout') {
            steps {
                echo 'Code checked out from SCM.'
            }
        }
        
        // --- NEW STAGE ADDED HERE ---
        stage('Tool Setup') {
            steps {
                echo 'Installing Python security tools (Bandit)...'
                // Jenkins container is based on Debian/Ubuntu, so we use apt and pip
                sh 'apt-get update && apt-get install -y python3-pip'
                sh 'pip install bandit'
            }
        }
        // --- END NEW STAGE ---

        // Static Analysis: Find common security flaws in source code
        stage('Security Scan - Bandit (SAST)') {
            steps {
                script {
                    echo 'Running SAST with Bandit...'
                    sh 'bandit -r . -o bandit-report.txt || true' 
                    archiveArtifacts artifacts: 'bandit-report.txt', onlyIfSuccessful: true
                }
            }
        }

        // ... rest of the stages remain the same ...
