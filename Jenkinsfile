pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install --upgrade pip'
                sh '.venv/bin/pip install -r requirements.txt pytest'
            }
        }

        stage('Test') {
            steps {
                sh '.venv/bin/pytest -v test_app.py'
            }
        }

        stage('Deploy') {
            steps {
                sh '''
                    mkdir -p "$JENKINS_HOME/hello-app-data"

                    if [ -f "$WORKSPACE/hello-app.pid" ]; then
                        APP_PID=$(cat "$WORKSPACE/hello-app.pid")
                        if kill -0 "$APP_PID" 2>/dev/null; then
                            kill "$APP_PID" || true
                        fi
                        rm -f "$WORKSPACE/hello-app.pid"
                    fi

                    nohup env DATA_DIR="$JENKINS_HOME/hello-app-data" GREETING="Hello from Jenkins!" JENKINS_NODE_COOKIE=dontKillMe "$WORKSPACE/.venv/bin/flask" --app app run --host=0.0.0.0 --port=5001 > "$WORKSPACE/flask-app.log" 2>&1 &

                    echo $! > "$WORKSPACE/hello-app.pid"
                '''
            }
        }

        stage('Verify') {
            steps {
                sh '''
                    for i in $(seq 1 15); do
                        if curl -fsS http://localhost:5001; then
                            echo
                            break
                        fi
                        sleep 2
                    done

                    curl -fsS http://localhost:5001
                    echo

                    echo "$BUILD_NUMBER" > version.txt
                '''

                archiveArtifacts artifacts: 'app.py,requirements.txt,test_app.py,Jenkinsfile,version.txt,flask-app.log', fingerprint: true
            }
        }
    }
}
