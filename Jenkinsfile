// Учебный пайплайн: гоняет тесты задачи, ключ которой стоит в имени ветки
// (например PYB-W1-03-strings → tests/w1/test_pyb_w1_03.py), и публикует Allure-отчёт.
// Если ключ в ветке не найден — гоняется весь набор тестов.
pipeline {
    agent any

    stages {
        stage('Setup') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -q -r requirements.txt
                '''
            }
        }
        stage('Tests') {
            steps {
                sh '''
                    . venv/bin/activate
                    KEY=$(echo "$BRANCH" | grep -oE 'PYB-W[0-9]+-[0-9]+' | head -1 || true)
                    if [ -n "$KEY" ]; then
                        WEEK=$(echo "$KEY" | sed -E 's/PYB-W([0-9]+)-.*/\\1/')
                        NUM=$(echo "$KEY" | sed -E 's/PYB-W[0-9]+-0*([0-9]+)/\\1/')
                        TARGET=$(printf 'tests/w%s/test_pyb_w%s_%02d.py' "$WEEK" "$WEEK" "$NUM")
                        echo "Задача $KEY -> $TARGET"
                        pytest "$TARGET" --clean-alluredir
                    else
                        echo "Ключ задачи в имени ветки не найден — полный прогон"
                        pytest --clean-alluredir
                    fi
                '''
            }
        }
    }

    post {
        always {
            // Требует установленного Allure Jenkins Plugin
            allure includeProperties: false, results: [[path: 'allure-results']]
        }
    }
}
