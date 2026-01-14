import pandas as pd 
from sklearn.model_selection import train_test_split

# Загрузка данных 
df = pd.read_csv("AllData.csv")

# Генерация train‑dataset и базовая очистка
# Предположим, что в AllData.csv уже есть необходимые столбцы:
# AD_ID, CPM, VIEWS, CLICKS, ACTIONS, CHANNEL_NAME, DATE.

# Удалим строки без целевой переменной
df = df.dropna(subset=['VIEWS'])

# Можно отфильтровать аномальные значения
df = df[(df['CPM'] > 0) & (df['VIEWS'] > 0)]

# Преобразуем DATE в datetime
df['DATE'] = pd.to_datetime(df['DATE'], errors='coerce')
df = df.dropna(subset=['DATE'])

# Создадим разбиение на train/test:
# На первом шаге используем только обязательные признаки
features = ['CPM', 'CHANNEL_NAME', 'DATE']
target = 'VIEWS'

df_model = df[features + [target]].copy()

X_train, X_test, y_train, y_test = train_test_split(
    df_model[features],
    df_model[target],
    test_size=0.2,
    random_state=42
)

# Обогащение данных (пример с извлечением признаков из DATE)
# Без внешних API уже можно обогатить данные за счёт времени:

def add_time_features(df):
    df = df.copy()
    df['day_of_week'] = df['DATE'].dt.dayofweek   # 0=Пн, 6=Вс
    df['month'] = df['DATE'].dt.month
    df['is_weekend'] = df['day_of_week'].isin([5, 6]).astype(int)
    return df

X_train = add_time_features(X_train)
X_test = add_time_features(X_test)

# Если вы подтянули данные по каналам (например, из TgStat) 
# в отдельный датафрейм channels_df:

# Пример структуры channels_df
# CHANNEL_NAME, SUBSCRIBERS, ER, TOPIC, PRICE_PER_LEAD
"""
channels_df = pd.read_csv("channels_features.csv")

# Мержим признаки каналов
X_train = X_train.merge(channels_df, on='CHANNEL_NAME', how='left')
X_test = X_test.merge(channels_df, on='CHANNEL_NAME', how='left')
"""
