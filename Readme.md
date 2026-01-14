# Telegram Ads Reach Prediction

Проект для прогнозирования количества просмотров (`VIEWS`) рекламных размещений в Telegram на основе исторических данных, обогащённых метриками каналов из TgStat, с REST API для инференса.

---

## 1. Функциональность проекта

**Основные компоненты:**

1. **ML‑модель (регрессия)**  
   - Прогнозирует `VIEWS` по входным параметрам:
     - `CPM` — стоимость за 1000 показов
     - `CHANNEL_NAME` — канал размещения
     - `DATE` — дата размещения
   - Поддерживает обогащение данными из TgStat:
     - количество подписчиков (`SUBSCRIBERS`)
     - вовлечённость (`ER`)
     - средний охват поста (`AVG_POST_REACH`)
     - категория/тематика (`CATEGORY`)
     - рост аудитории, частота постинга, CPL и др.

2. **REST API (FastAPI)**  
   - Эндпоинт `/predict`:
     - **Вход:** `CPM`, `CHANNEL_NAME`, `DATE`
     - **Выход:** прогноз `VIEWS`
   - Готов к интеграции во внутренние инструменты медиапланирования.

3. **Сборщик данных TgStat**  
   - Автоматически вытягивает метрики по каналам через TgStat API.
   - Формирует файл `channels_features.csv`, используемый при обучении модели.

4. **Полный ML‑пайплайн**  
   - EDA (минимальный в текущей версии),
   - очистка и подготовка данных,
   - обогащение метриками каналов,
   - обучение модели с GridSearch + кросс‑валидацией,
   - сохранение обученной модели в `models/model.joblib`.

5. **Генератор synthetic data**  
   - Генерирует синтетический датасет с признаками:
     - `CPM`, `CHANNEL_NAME`, `DATE`, `VIEWS`
   - Используется для отладки и тестирования полного конвейера без реальных данных.

---

## 2. Структура проекта

```text
project/
│
├─ data/
│   ├─ AllData.csv                 # (опционально) исторические данные
│   ├─ TestDataset.csv             # шаблон для предсказаний
│   ├─ channels_features.csv       # метрики каналов (TgStat)
│   └─ synthetic_data.csv          # синтетический датасет
│
├─ models/
│   └─ model.joblib                # обученная модель (Pipeline)
│
├─ app/
│   ├─ __init__.py
│   ├─ main.py                     # FastAPI приложение
│   └─ schemas.py                  # Pydantic-схемы запросов/ответов
│
├─ scripts/
│   ├─ collect_tgstat.py           # сбор метрик каналов из TgStat
│   ├─ train_model.py              # обучение модели
│   └─ generate_synthetic.py       # генерация synthetic data
│
├─ run_pipeline.sh                 # скрипт запуска конвейера (Linux/macOS)
├─ run_pipeline.bat                # скрипт запуска конвейера (Windows)
├─ requirements.txt
└─ README.md
---

🎯 Что мы сделаем
    Сгенерируем 10 случайных Telegram‑каналов из разных тематик.
    Напишем функцию для запроса метрик TgStat API.
    Соберём обогащённый dataset с метриками каналов.
    Подготовим генератор датасета для обучения модели.

📌 Что мы получили

Теперь у тебя есть таблица с:
    количеством подписчиков
    ER
    средним охватом постов
    тематикой
    CPL
    ростом аудитории
    частотой публикаций
    количеством рекламных постов

Эти признаки можно использовать для:
    обогащения AllData.csv
    улучшения модели прогнозирования VIEWS
    построения более точной регрессии
---
pip install -r requirements.txt

Для обогащения данных необходимо получить API‑токен TgStat и указать его в:
    scripts/collect_tgstat.py
TGSTAT_API_KEY = "YOUR_TOKEN_HERE"

5. Шаги работы с проектом
5.1. Вариант А: Использование синтетических данных (режим отладки)
    Сгенерировать synthetic dataset
python scripts/generate_synthetic.py
В итоге будет файл data/synthetic_data.csv.
(Опционально) Скопировать synthetic_data как AllData
cp data/synthetic_data.csv data/AllData.csv

(Опционально) Собрать метрики каналов через TgStat
Если в синтетическом датасете используются реальные CHANNEL_NAME, можно дополнительно обогатить данные:
python scripts/collect_tgstat.py

Результат: data/channels_features.csv.
Обучить модель
python scripts/train_model.py
Результат: models/model.joblib.
Запустить REST API
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

Проверить API

    Документация Swagger:
    http://localhost:8000/docs

curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "cpm": 250,
    "channel_name": "vc_ru",
    "date": "2025-01-10"
  }'


6. Модель и метрики

    Тип задачи: регрессия.
    Целевая переменная: VIEWS.
    Основная метрика: MAE (Mean Absolute Error) — средняя абсолютная ошибка.
    Дополнительная метрика: RMSE (Root Mean Squared Error).

Модель построена на основе:

    RandomForestRegressor + Pipeline + ColumnTransformer (OneHotEncoder + SimpleImputer).
    Гиперпараметры подбираются через GridSearchCV с кросс‑валидацией.

8. Следующие шаги (идея развития)

    Добавить логирование запросов и ошибок.
    Добавить эндпоинт /health и /model_info.
    Вынести конфигурацию (пути к файлам, токены) в .env.

Telegram Ads Reach Predictor
ML‑сервис для прогнозирования охватов рекламных размещений в Telegram

🚀 1. Описание проекта

Telegram Ads Reach Predictor — это ML‑решение, которое прогнозирует количество просмотров (VIEWS) рекламного поста в Telegram на основе:

    стоимости размещения (CPM),
    канала (CHANNEL_NAME),
    даты размещения (DATE),
    а также расширенных метрик канала, полученных через TgStat API.

Проект включает:

    ML‑модель (регрессия)
    REST API сервис (FastAPI)
    автоматический сборщик данных TgStat
    полный ML‑пайплайн (EDA → обучение → инференс)
    генератор synthetic data
    Docker‑окружение для быстрого запуска

💼 2. Бизнес‑ценность

Проблема рекламодателей в Telegram — отсутствие прозрачности и предсказуемости охватов.
Один и тот же CPM на разных каналах даёт радикально разные результаты, что приводит к:

    неэффективному расходованию бюджета,
    невозможности прогнозировать KPI,
    сложности в выборе каналов,
    рискам переплаты за размещение.

Наше решение позволяет:
✔ Оптимизировать бюджет

Модель прогнозирует ожидаемый охват, что позволяет распределять бюджет между каналами рационально.
✔ Оценивать эффективность каналов

Сервис выявляет каналы с низкой отдачей и помогает избегать неэффективных размещений.
✔ Обосновывать цену размещения

Прогнозируемые охваты помогают вести переговоры с владельцами каналов.
✔ Прогнозировать KPI кампаний

На основе связки VIEW → CLICK → ACTION можно заранее оценить результативность кампании.

🏆 3. Критерии оценки (как проект закрывает требования хакатона)
Критерий	Как реализовано
Качество модели	Используется GridSearchCV + кросс‑валидация, MAE/RMSE, обогащение TgStat
Полнота пайплайна	EDA → очистка → фичи → обучение → API → инференс
Бизнес‑ценность	Прогноз охватов, оптимизация бюджета, оценка каналов
Техническая реализация	FastAPI, Docker, ML‑pipeline, автоматический сбор данных
Работа с внешними API	TgStat API для обогащения каналов
Готовность к продакшену	REST API, docker-compose, модульная структура

🧠 4. Архитектура решения
Telegram Ads Reach Predictor
│
├── Data Layer
│   ├── AllData.csv
│   ├── TestDataset.csv
│   ├── channels_features.csv (TgStat)
│   └── synthetic_data.csv
│
├── ML Layer
│   ├── EDA
│   ├── Feature Engineering
│   ├── Model Training (RandomForest + Pipeline)
│   └── model.joblib
│
├── API Layer
│   └── FastAPI сервис /predict
│
├── Automation
│   ├── TgStat collector
│   ├── Synthetic data generator
│   └── Full pipeline scripts
│
└── Deployment
    ├── Dockerfile
    └── docker-compose.yml


docker-compose up --build
API
http://localhost:8000/docs

🧪 6. Пример запроса к API

POST /predict
{
  "cpm": 250,
  "channel_name": "vc_ru",
  "date": "2025-01-10"
}
Ответ:
{
  "views": 15342.77
}

7.1. Эндпоинты
POST /predict

Описание:  
Возвращает прогноз VIEWS для рекламного размещения в Telegram.
{
  "cpm": 300.0,
  "channel_name": "vc_ru",
  "date": "2025-01-15"
}


📚 8. Используемые технологии

    Python 3.10+
    scikit‑learn
    pandas
    FastAPI
    Uvicorn
    TgStat API
    Docker / Docker Compose

📈 9. Метрики качества

Основная метрика:
    MAE (Mean Absolute Error) — устойчива к выбросам, интерпретируема.

Дополнительная:
    RMSE — штрафует большие ошибки.

🧩 10. Возможности расширения

    Добавление LLM‑аналитики по каналам (тональность, тематика).
    Использование LightGBM / CatBoost для повышения точности.
    Автоматический мониторинг качества модели.
    A/B‑тестирование стратегий медиапланирования.

Такой датасет можно:
    использовать вместо AllData.csv для отладки пайплайна,
    прогнать через train_model.py, чтобы проверить end‑to‑end.

Что дальше

уже есть:
    FastAPI сервис для инференса.
    Скрипт автоматического сбора метрик из TgStat.
    ML‑пайплайн: EDA (минимальный), обучение, сохранение модели.
    Генератор synthetic data для тестов.

Дальше можно:
    добавить логирование запросов к API и метрик качества,
    сделать отдельный эндпоинт /health и /model_info,
    написать небольшой README с инструкцией: “как запустить всё с нуля”.

Если хочешь, следующим шагом могу:
    помочь оформить README как документацию для команды/жюри,
    или добавить batch‑скрипт, который по шагам: генерирует synthetic → обучает модель → запускает API.

===
4. Генератор synthetic data для тестирования модели (scripts/generate_synthetic.py)

Нужен для:

    нагрузочного тестирования,
    проверки API,
    отладки пайплайна без реальных данных.

Задача: сгенерировать набор записей с полями:

    CPM
    CHANNEL_NAME (случайный выбор из списка)
    DATE (случайные даты в диапазоне)
    опционально — VIEWS, если хочешь псевдореалистичную зависимость.

scripts/train_model.py
После запуска python scripts/train_model.py у тебя появится models/model.joblib, который уже использует FastAPI.

3. Полный ML‑пайплайн (EDA → обучение → инференс → API)

Сделаем скрипт scripts/train_model.py, где:
    Загружаем AllData.csv и channels_features.csv.
    Делем базовый EDA (лог/принты/пара графиков — по желанию).
    Обогащаем данными из TgStat.
    Доавляем временные признаки.
    Собираем Pipeline (preprocessor + модель).
    Обучаем, считаем MAE/RMSE.
    Сохраняем model.joblib, который уже используется FastAPI.

1.2. Pydantic-схемы (app/schemas.py)
1.3. FastAPI приложение (app/main.py)

Здесь:
    загружаем готовый pipeline (препроцессинг + модель), сохранённый через joblib;
    определяем эндпоинт /predict с входом PredictRequest;
    при инференсе собираем датафрейм с одним наблюдением.

✅ 1. Список 10 случайных каналов (разные тематики)

Ты можешь заменить на свои, но вот примерный набор:
Канал	Тематика
@rian_ru	Новости
@vc_ru	Бизнес / IT
@overhear	Развлечения
@finanzru	Финансы
@meduzaio	СМИ
@codingheroes	Программирование
@psychologytoday	Психология
@designpub	Дизайн
@sportexpress	Спорт
@lifestyleblog	Лайфстайл

Как это всё использовать вместе

    Генератор каналов:
        generate_synthetic_channels_metrics() → data/channels_features.csv

    Генератор датасета:
        generate_synthetic_dataset() → data/synthetic_data.csv или AllData.csv

    Генератор аномалий:
        inject_cpm_anomalies, inject_views_anomalies → стресс‑тесты модели

    Hypothesis‑тесты:
        pytest -q → property-based тестирование стабильности утилит

▶ Запуск stress‑test
python scripts/stress_test.py

Отлично, давай добавим в проект полноценный stress‑test модуль, который:

    Генерирует нормальный синтетический датасет
    Генерирует аномальный датасет (через anomaly‑injector)
    Обучает две модели (baseline и anomaly‑trained)
    Сравнивает метрики (MAE, RMSE)
    Выводит отчёт в консоль
    Сохраняет результаты в logs/stress_test_report.txt
Можно сделать отдельный тестовый сценарий, где ты обучаешь модель на “грязных” данных и смотришь, как падают метрики.

3. Property-based testing через Hypothesis

Теперь сделаем тесты, которые будут генерировать рандомные DataFrame’ы и проверять, что:
    add_time_features не ломает структуру,
    validate_dataframe корректно реагирует,
    генераторы аномалий не нарушают базовые инварианты (например, типы и колонки).

Пример использования для стресс‑теста:

df = generate_synthetic_dataset()
df_anom = inject_cpm_anomalies(df, fraction=0.1)
df_anom = inject_views_anomalies(df_anom, fraction=0.1)

2. Генератор аномалий для тестирования устойчивости

Сделаем ещё две функции:

    inject_cpm_anomalies — выбросы по CPM (очень низкий / очень высокий / отрицательный),
    inject_views_anomalies — странные значения по VIEWS (слишком большие/нулевые/отрицательные).

1. Генератор каналов (синтетические метрики TgStat)

Добавим в utils/generator.py функции для генерации:
    списка каналов,

    таблицы channels_features.csv с полями:

        CHANNEL_NAME
        SUBSCRIBERS
        ER
        AVG_POST_REACH
        CATEGORY
        GROWTH_30D
        CPL
        ADS_COUNT
        POSTING_FREQUENCY

добавим три уровня “нагрузки” на модель.

    Генератор синтетических метрик каналов (аналог TgStat).
    Генератор аномалий (CPM, VIEWS, даты, каналы).
    Property-based тесты через Hypothesis, которые будут пытаться “сломать” твой пайплайн.

Генерация dataset

✅ 2. Как использовать генератор в любом месте проекта
✅ 3. Интеграция в run_pipeline.sh / .bat
python -c "from utils.generator import generate_synthetic_dataset; generate_synthetic_dataset()"
from utils.generator import generate_synthetic_dataset
df = generate_synthetic_dataset(n_rows=2000)
В CI:
python -c "from utils.generator import generate_synthetic_dataset; generate_synthetic_dataset()"
В тестах:
tests/test.py

utils/validation
Использование в train_model.py:
from utils.validation import validate_dataframe

if not validate_dataframe(df, "AllData"):
    raise ValueError("Dataset validation failed")

подключим dataset generator как полноценный модуль utils/generator.py
генерировал синтетический датасет,
 - мог использоваться в пайплайнах, тестах и CI,
 - имел конфигурацию через config.py,
 - логировал процесс,
 - возвращал DataFrame и/или сохранял файл.

 Аналитика MLflow — можно открыть MLflow UI локально и посмотреть:
    параметры модели,
    метрики,
    сравнение экспериментов.

Готовность к CD — модель можно автоматически деплоить.
