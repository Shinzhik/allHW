import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# читаю логи
win_df = pd.read_csv("WinEventLog.csv")
dns_df = pd.read_csv("DNS.csv")

print("WinEventLog:")
print(win_df.head())
print()

print("DNS:")
print(dns_df.head())
print()

# event id, которые можно считать подозрительными
bad_ids = [4625, 4672, 4688, 4720, 4728, 4732]

if "EventID" in win_df.columns:
    win_df = win_df.dropna(subset=["EventID"])
    win_df["EventID"] = win_df["EventID"].astype(int)

win_bad = win_df[win_df["EventID"].isin(bad_ids)]
win_counts = win_bad["EventID"].value_counts()

print("Подозрительные event id:")
print(win_counts)
print()

if "query" in dns_df.columns:
    dns_df = dns_df.dropna(subset=["query"])
    dns_df["query"] = dns_df["query"].astype(str).str.lower()

dns_df["is_bad"] = False

for i in dns_df.index:
    domain = dns_df.loc[i, "query"]

    if len(domain) > 30:
        dns_df.loc[i, "is_bad"] = True
    elif domain.count(".") >= 3:
        dns_df.loc[i, "is_bad"] = True
    elif "malware" in domain or "evil" in domain or "bad" in domain:
        dns_df.loc[i, "is_bad"] = True

dns_bad = dns_df[dns_df["is_bad"] == True]
dns_counts = dns_bad["query"].value_counts()

print("Подозрительные DNS:")
print(dns_bad[["query"]].head(10))
print()

rows = []

for event_id, count in win_counts.items():
    rows.append(["WinEventLog", str(event_id), count])

for domain, count in dns_counts.items():
    rows.append(["DNS", domain, count])

result_df = pd.DataFrame(rows, columns=["type", "event", "count"])
top10 = result_df.sort_values("count", ascending=False).head(10)

print("Топ 10:")
print(top10)
print()

plt.figure(figsize=(12, 6))
sns.barplot(data=top10, x="event", y="count", hue="type")
plt.title("Топ подозрительных событий")
plt.xlabel("Событие")
plt.ylabel("Количество")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top10_suspicious.png")
plt.show()
