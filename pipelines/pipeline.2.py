# Кодирование категорий и финальная подготовка данных
# Используем ColumnTransformer и Pipeline из scikit‑learn:

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, root_mean_squared_error
from pipelines import add_time_features, channels_df

# Явно зададим признаки после обогащения
numeric_features = ['CPM', 'day_of_week', 'month', 'is_weekend',
                    'SUBSCRIBERS', 'ER', 'PRICE_PER_LEAD']
categorical_features = ['CHANNEL_NAME', 'TOPIC']

# Обработка численных признаков
numeric_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='median'))
])

# Обработка категориальных признаков
categorical_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('onehot', OneHotEncoder(handle_unknown='ignore'))
])

# Объединяем всё в единый препроцессор
preprocessor = ColumnTransformer(
    transformers=[
        ('num', numeric_transformer, numeric_features),
        ('cat', categorical_transformer, categorical_features)
    ]
)

# Модель (пример — RandomForestRegressor)
model = RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)

# Общий пайплайн: препроцессинг + модель
clf = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('model', model)
])

# Обучение
clf.fit(X_train, y_train)

# оценка качества модели
y_pred = clf.predict(X_test)

mae = mean_absolute_error(y_test, y_pred)
rmse = root_mean_squared_error(y_test, y_pred, squared=False)

print(f"MAE: {mae:.2f}")
print(f"RMSE: {rmse:.2f}")

# Применение модели к TestDataset.csv и сохранение результата
# Загружаем тестовый шаблон
test_df = pd.read_csv("TestDataset.csv")
test_df['DATE'] = pd.to_datetime(test_df['DATE'], errors='coerce')

# Добавляем временные признаки
test_df = add_time_features(test_df)

# Мержим признаки каналов
test_df = test_df.merge(channels_df, on='CHANNEL_NAME', how='left')

# Прогнозируем VIEWS
test_views_pred = clf.predict(
    test_df[features + [
        'day_of_week', 
        'month', 
        'is_weekend',
        'SUBSCRIBERS', 
        'ER', 
        'PRICE_PER_LEAD', 
        'TOPIC'
    ]]
)

test_df['VIEWS'] = test_views_pred

# Сохраняем результат
test_df.to_csv("TestDataset_with_predictions.csv", index=False)
