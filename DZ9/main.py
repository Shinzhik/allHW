import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# читаю json
_df = pd.read_json("events.json")

print("Первые строки:")
print(_df.head())
print()

# считаю количество событий
signature_counts = _df["signature"].value_counts()

print("Считаю, каких событий больше:")
print(signature_counts)

plt.figure(figsize=(10, 6))
sns.barplot(x=signature_counts.index, y=signature_counts.values)
plt.title("Распределение событий")
plt.xlabel("Тип события")
plt.ylabel("Количество")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("chart.png")
plt.show()
