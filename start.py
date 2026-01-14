import pandas as pd
import matplotlib.pyplot as plt
from utils.generator import generate_synthetic_channels_metrics 

# запуск генератора dataset
generate_synthetic_channels_metrics()

# Загрузка данных
df = pd.read_csv("AllData.csv")

# Быстрый взгляд на данные
print(df.head())
print(df.info())
print(df.describe(numeric_only=True))

# Проверим пропуски
print(df.isna().sum())

# Распределение целевой переменной
df['VIEWS'].hist(bins=50)
plt.title('Distribution of VIEWS')
plt.xlabel('VIEWS')
plt.ylabel('Count')
plt.show()

# Зависимость VIEWS от CPM
plt.scatter(df['CPM'], df['VIEWS'], alpha=0.3)
plt.xlabel('CPM')
plt.ylabel('VIEWS')
plt.title('CPM vs VIEWS')
plt.show()
