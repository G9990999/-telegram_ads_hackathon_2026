Data‑Driven Forecaster

Participants are required to develop a system capable of identifying complex patterns and generating predictions based on the provided anonymized data. The solution must evaluate how different factors influence the final outcome.
Task Instructions

In the “Documents” section, you will find two files:
1) AllData.csv (All data)

This file is used to train your system. It contains a broader dataset for analysis and model training. If necessary, you may enrich or extend this dataset.
2) TestDataset.csv (Test dataset)

This is a template file for uploading the results of your solution. It simulates the system’s input parameters and contains the columns CPM, CHANNEL_NAME, DATE, and an empty column VIEWS.
Your model’s task is to determine and fill in the VIEWS column based on the input parameters.
How to work with TestDataset.csv

    Download the TestDataset.csv  file to your computer.

    Pass it to your model — it must fill in the last empty column VIEWS.

    Upload the completed file with predicted values as your solution.

Files can be uploaded once every 30 seconds. After evaluation, you will receive your score. The ideal score is 0.
Problem Background

Advertising campaign planning on Telegram is currently done randomly, without understanding the expected reach for a given CPM on a specific channel.
This leads to inefficient budget allocation and difficulties in evaluating KPIs.
Product Goal

Create a working prototype of an ML model and a web service (API only, no interface) that allows advertising managers and marketers to estimate the potential reach of an ad before launching it.
This will help optimize campaign budgets and improve media planning efficiency.
Solution Requirements

Using a CSV dataset containing statistics on Telegram ads over a 2‑year period, build an AI model that predicts the key performance metric — number of views (VIEWS).
Model Workflow
Training phase

The model is trained on historical data where each observation contains:

    AD_ID — unique identifier of the advertisement

    CPM — cost per 1000 impressions (main feature)

    VIEWS — target variable (number of views)

    CLICKS, ACTIONS — number of clicks and target actions

    CHANNEL_NAME — placement channel (categorical feature)

    DATE — placement date

Prediction phase

After training, the model must generate predictions based on three input parameters:

    CPM — cost per 1000 impressions

    DATE — placement date

    CHANNEL_NAME — placement channel

Task

Perform an initial exploratory data analysis (EDA), then create and train a regression model that accurately predicts VIEWS.

You are allowed to enrich the data using external Telegram analytics APIs (e.g., TgStat) to extract additional channel characteristics.

The final solution is a REST API web service that accepts input parameters and returns a prediction.
Theoretical Background: Forecasting Reach in Digital Advertising

Describe the marketing context based on the calculation and use of CPM (Cost per mille):

    CPM is the direct price of visibility.

    Reach is the amount of visibility.

Explain the emergence of non‑linear relationships between CPM and audience reach.

CHANNEL_NAME represents the audience profile.
Identify additional hidden channel characteristics that critically improve prediction quality:

    Number of subscribers

    ER (Engagement Rate) — affects virality and organic view growth

    Channel topic and target audience — financial vs. entertainment channels have different conversion rates from impressions to views

    Price per lead — available via TgStat

DATE — Placement Date

The date contains temporal trends and seasonality. It encodes audience activity:

    Day of the week and time of day (evenings → higher activity)

    Seasonality (holidays, sales seasons, end of month)

    Social and market events that cause spikes in attention in thematic channels

Questions the AI Model Should Answer

    “How many views can we expect on channel X on Friday at CPM = Y?”

    “How will reach change if we increase CPM by 20%?”

    “Which of two channels with the same topic will give us higher reach for the same budget?”

Business Value

The final model becomes a data‑driven media planning tool.

Capabilities:

    Optimizes budget allocation across channels based on predictions

    Justifies ad placement pricing and supports negotiations

    Predicts KPIs — using VIEW → CLICK conversion to estimate reach and clicks

    Reduces risks by identifying inefficient channels

Model Requirements

    Perform EDA

    Develop and train an AI regression model to predict VIEWS

    Use input features: CPM, CHANNEL_NAME, DATE

    Data enrichment via TgStat is allowed

    Main quality metric — comparison of actual vs. predicted VIEWS

Если хочешь, я могу также:
— оформить это как PDF‑документ,
— сократить текст до краткого технического задания,
— или адаптировать под формат хакатона/презентации.
---
Краткое техническое задание (сжатая версия)

Цель:  
Разработать ML‑модель и REST API‑сервис для прогноза количества просмотров (VIEWS) рекламных размещений в Telegram на основе исторических данных.

Входные данные:

    Обучающий датасет: AllData.csv

    Тестовый датасет: TestDataset.csv с полями
    CPM, CHANNEL_NAME, DATE, VIEWS (пусто)

Функционал модели:

    Провести EDA (Exploratory Data Analysis)

    Построить и обучить регрессионную модель для прогноза VIEWS

    Используемые обязательные признаки для инференса:
    CPM, CHANNEL_NAME, DATE

    Допускается обогащение данных через внешние API аналитики Telegram‑каналов (например, TgStat):

        количество подписчиков

        ER (Engagement Rate)

        тематика канала

        стоимость лида и др.

Выход:

    Заполненный столбец VIEWS в TestDataset.csv

    REST API‑сервис, принимающий CPM, CHANNEL_NAME, DATE и возвращающий прогноз VIEWS.

Метрика качества:  
Сравнение реальных и предсказанных VIEWS (например, MSE/RMSE/MAE, но в системе “идеальное значение — 0”).
1. Теория: прогнозирование охватов в digital‑рекламе
1.1. CPM и охват: базовый контекст

    CPM (Cost per mille) — стоимость 1000 показов.
    Фактически это цена видимости: сколько стоит обеспечить аудитории 1000 контактов с рекламным сообщением.

    Охват (Reach) — количество уникальных пользователей, которые увидели рекламу (или, в упрощении для Telegram, количество просмотров/видимостей).

Связка простая в теории:
при фиксированном бюджете Budget и CPM:
Impressions=BudgetCPM⋅1000

В реальности “Impressions → Views/Reach” — это не линейный и не детерминированный переход, зависящий от аудитории и канала.
1.2. Почему связь между CPM и охватом нелинейна

Несмотря на то что CPM задаёт “цену за 1000 показов”, фактический охват и количество просмотров часто ведут себя нелинейно:

    Эффект насыщения:  
    при увеличении CPM/бюджета после некоторой точки дополнительные показы дают меньше новых просмотров (часть аудитории уже “перегрета”).

    Пороговые эффекты:  
    чтобы зайти на качественный крупный канал, нужно минимальное CPM/бюджет — ниже порога охват ≈ 0, выше — резкий рост.

    Алгоритмы платформы и органика:  
    хорошее объявление с высоким ER может получать доп. органические просмотры (репосты, сохранения). Тогда при том же CPM охват растёт быстрее за счёт “бесплатной” виральности.

    Конкуренция за внимание:  
    в перегретых нишах CPM растёт, но фактический прирост охвата меньше ожидаемого, потому что внимание аудитории уже распределено между многими рекламодателями.

На графике “CPM → VIEWS” вы часто увидите S‑образную или вогнутую кривую, а не прямую линию.
1.3. CHANNEL_NAME как портрет аудитории

CHANNEL_NAME — это не просто идентификатор площадки, а свернутый портрет аудитории:

    тематика (финансы, развлечения, бизнес, lifestyle)

    уровень дохода, образовательный уровень

    стиль потребления контента (любят длинные тексты, мемы, новости, аналитику и т.д.)

    терпимость к рекламе (баннерная слепота, доверие к рекомендациям автора)

Поэтому один и тот же CPM на двух каналах может давать кардинально разный охват и конверсии.
1.4. Скрытые характеристики каналов, важные для прогноза

Помимо явного CHANNEL_NAME, можно выделить скрытые/производные признаки:

    Количество подписчиков:  
    максимум потенциального охвата, “ёмкость” канала.

    ER (Engagement Rate):  
    доля активной аудитории. Высокий ER → выше шанс, что рекламный пост заметят, пересылат, обсудят → рост views и органики.

    Тематика и ЦА:

        финансовые/деловые каналы — меньше шумных просмотров, но более “тяжёлые” пользователи;

        развлекательные — много быстрых просмотров, но не всегда высокая глубина взаимодействия.

    Частота публикаций:  
    слишком много контента — часть постов “захоранивается”; слишком мало — аудитория заходит редко.

    Исторический CPM/price‑range:  
    каналы с consistently высоким CPM обычно имеют доказанную эффективность, но могут быть в стадии насыщения.

    Возраст канала:  
    новые/быстро растущие каналы могут иметь завышенный ER и нестабильные просмотры.

    Доля рекламы в контенте:  
    если канал перегружен рекламой, аудитория начинает её игнорировать, и реальные просмотры рекламных постов падают.

    Price per lead / конверсия из views в целевое действие:  
    косвенно отражает качество контакта с аудиторией.

Все эти признаки — кандидаты для обогащения данных и улучшения точности модели.
2. Примеры на основе scikit‑learn (Python)

Ниже — простой, “сквозной” пример: от чтения данных до обучения модели, с шагами EDA, очистки, обогащения и тренировки.
2.1. Загрузка и первичный анализ данных (EDA)
