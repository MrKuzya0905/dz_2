import pandas as pd 
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import missingno as msno
from sklearn.impute import SimpleImputer
import time
import time

# =========================
# Завдання 1
# Читання частинами (chunksize)
# =========================

file_path = "homework.csv"

chunk_size = 10000

total_sum = 0
total_count = 0

# Читаємо файл частинами
for chunk in pd.read_csv(file_path, chunksize=chunk_size):
    total_sum += chunk["Price"].sum()
    total_count += chunk["Price"].count()

average_price = total_sum / total_count

print("Середня ціна:", average_price)


# =========================
# Завдання 2
# Оптимізація типів даних (dtype)
# =========================

start = time.time()

df_default = pd.read_csv(file_path)

end = time.time()

default_time = end - start

default_memory = df_default.memory_usage(deep=True).sum() / 1024**2

print("\n=== Без оптимізації ===")
print(f"Час читання: {default_time:.4f} секунд")
print(f"Використання пам'яті: {default_memory:.2f} MB")

print(df_default.dtypes)

optimized_dtypes = {
    "CustomerID": "int32",
    "Quantity": "int16",
    "Price": "float32"
}

start = time.time()

df_optimized = pd.read_csv(
    file_path,
    dtype=optimized_dtypes
)

end = time.time()

optimized_time = end - start

optimized_memory = (
    df_optimized.memory_usage(deep=True).sum() / 1024**2
)

print("\n=== Після оптимізації ===")
print(f"Час читання: {optimized_time:.4f} секунд")
print(f"Використання пам'яті: {optimized_memory:.2f} MB")

print(df_optimized.dtypes)


# =========================
# Завдання 3
# Конвертація у Parquet
# =========================

parquet_file = "homework.parquet"

df_optimized.to_parquet(
    parquet_file,
    engine="pyarrow",
    index=False
)

print("\nФайл успішно збережено у форматі Parquet")

start = time.time()

csv_df = pd.read_csv(
    file_path,
    dtype=optimized_dtypes
)

csv_time = time.time() - start

csv_memory = csv_df.memory_usage(deep=True).sum() / 1024**2

start = time.time()

parquet_df = pd.read_parquet(parquet_file)

parquet_time = time.time() - start

parquet_memory = (
    parquet_df.memory_usage(deep=True).sum() / 1024**2
)


print("\n=== Порівняння CSV vs Parquet ===")

print(f"CSV час читання: {csv_time:.4f} секунд")
print(f"CSV пам'ять: {csv_memory:.2f} MB")

print(f"Parquet час читання: {parquet_time:.4f} секунд")
print(f"Parquet пам'ять: {parquet_memory:.2f} MB")