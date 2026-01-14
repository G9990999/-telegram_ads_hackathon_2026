Обновлённый scripts/train_model.py с MLflow

Этот вариант:
    логирует параметры модели и метрики в MLflow,
    сохраняет модель и в models/model.joblib, и в MLflow.

Интеграция тестов и MLflow в CI

В ci.yml тесты уже есть, MLflow в CI обычно не запускают с UI, но логирование в файловую систему
добавить шаг, который сохраняет артефакты (models/model.joblib, mlruns/) в GitHub Actions,
или отдельный job, который пушит обученную модель в S3/registry.
добавим в CI‑пайплайн шаг, который сохраняет артефакты:

    обученную модель models/model.joblib
    всю директорию mlruns/ (история экспериментов MLflow)

Это позволит:

    скачивать модель после CI‑прогона,
    анализировать эксперименты MLflow локально,
    использовать артефакты в CD‑этапе (деплой).

Ниже — полностью готовый блок для GitHub Actions.

trained-model/model.joblib

скачать артефакты прямо из интерфейса GitHub Actions:
Actions → конкретный workflow → Artifacts

📦 Что теперь будет происходить
После каждого пуша в main:

Артефакт 2: MLflow эксперименты
mlflow-runs/
1. Модель обучается

python scripts/train_model.py
2. GitHub Actions сохраняет:
Артефакт 1: модель

✅ Обновлённый .github/workflows/ci.yml с сохранением артефактов

Добавляем два шага:
    Upload model artifact
    Upload MLflow experiment logs

Вот готовый YAML‑фрагмент, который можно вставить в твой CI‑пайплайн: ci.yml

Запуск всех тестов
pytest -q

Запуск MLflow UI

После обучения:
mlflow ui
http://127.0.0.1:5000
