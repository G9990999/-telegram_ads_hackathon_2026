Структура проекта с тестами и MLflow

project/
│
├─ app/
├─ utils/
├─ scripts/
├─ pipelines/
├─ tests/
│   ├─ test_utils.py
│   ├─ test_train_model.py
│   └─ conftest.py
│
├─ config.py
├─ mlruns/            # будет создан MLflow автоматически
└─ README.md

✅ Готовая структура проекта

project/
│
├─ app/
│   ├─ main.py
│   └─ schemas.py
│
├─ utils/
│   ├─ __init__.py
│   └─ util.py          ← общие функции
│
├─ scripts/
│   ├─ train_model.py   ← использует util.py
│   ├─ collect_tgstat.py
│   └─ generate_synthetic.py
│
├─ pipelines/
│   └─ pipeline.py      ← использует util.py
│
├─ data/
│   ├─ AllData.csv
│   ├─ channels_features.csv
│   └─ synthetic_data.csv
│
├─ models/
│   └─ model.joblib
│
├─ docker-compose.yml
├─ Dockerfile
└─ README.md

Функционал

✔ Централизованная конфигурация

Все пути, параметры модели, API‑ключи — в одном месте.
✔ Логирование

Единый логгер для всех модулей, лог‑файлы в /logs.
✔ Автоматическая валидация данных

Перед обучением модель проверяет корректность датасета.
✔ CI/CD пайплайн

Автоматическая проверка, обучение модели и сборка Docker‑образа.

✅ 3. Автоматическая валидация данных

Использование логов
from utils.logger import logger

logger.info("Model training started") 
logger.error("Missing column: CPM")
