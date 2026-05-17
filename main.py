import pandas as pd 
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import missingno as msno
from sklearn.impute import SimpleImputer
import time

# ==========================
# Завдання 1
# ==========================

data = {
    'TransactionID': [501, 502, 503, 504, 505],
    'TransactionDate': [
        '2023-12-01',
        '31/12/2023',
        'December 15, 2023',
        '2023/12/20',
        '2023-13-01'
    ]
}

transactions_df = pd.DataFrame(data)

transactions_df['TransactionDate'] = pd.to_datetime(
    transactions_df['TransactionDate'],
    errors='coerce',
    dayfirst=True
)

transactions_df['Year'] = transactions_df['TransactionDate'].dt.year
transactions_df['Month'] = transactions_df['TransactionDate'].dt.month

print("Завдання 1:")
print(transactions_df)


# =========================
# Завдання 2
# =========================

timestamps_df = pd.DataFrame({
    'TimestampID': [601, 602, 603, 604],
    'UnixTimestamp': [1704067200, 1704153600, 1704240000, 1704326400]
})

# Конвертація Unix Timestamp у datetime
timestamps_df['Datetime'] = pd.to_datetime(
    timestamps_df['UnixTimestamp'],
    unit='s'
)

timestamps_df['Year'] = timestamps_df['Datetime'].dt.year
timestamps_df['Month'] = timestamps_df['Datetime'].dt.month
timestamps_df['Day'] = timestamps_df['Datetime'].dt.day
timestamps_df['Hour'] = timestamps_df['Datetime'].dt.hour

print("\nЗавдання 2:")
print(timestamps_df)


# ==========================
# Завдання 3
# ==========================

dates_df = pd.DataFrame({
    'EntryID': [701, 702, 703, 704, 705],
    'DateString': [
        '2024-02-30',
        '02/28/2024',
        '2024/03/15',
        'March 32, 2024',
        '2024-04-10'
    ]
})

dates_df['ConvertedDate'] = pd.to_datetime(
    dates_df['DateString'],
    errors='coerce'
)

print("\nЗавдання 3:")
print(dates_df)