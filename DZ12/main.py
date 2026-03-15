import pyshark
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

pcap_file = "capture.pcap"
rows = []

print("Читаю дамп...")

capture = pyshark.FileCapture(pcap_file, display_filter="dns")

for packet in capture:
    try:
        if hasattr(packet, "ip") and hasattr(packet, "dns"):
            if hasattr(packet.dns, "qry_name"):
                rows.append([
                    packet.sniff_time,
                    packet.ip.src,
                    packet.ip.dst,
                    packet.dns.qry_name
                ])
    except:
        pass

capture.close()

df = pd.DataFrame(rows, columns=["time", "src_ip", "dst_ip", "domain"])

if len(df) == 0:
    print("Ничего не нашлось")
else:
    print("Найдено DNS-запросов:", len(df))
    print(df.head())

    df.to_csv("dns_requests.csv", index=False)
    print("Сохранил dns_requests.csv")

    top_domains = df["domain"].value_counts().head(10)
    print()
    print("Топ доменов:")
    print(top_domains)

    plt.figure(figsize=(10, 6))
    sns.barplot(x=top_domains.values, y=top_domains.index)
    plt.title("Топ DNS-доменов")
    plt.xlabel("Количество")
    plt.ylabel("Домен")
    plt.tight_layout()
    plt.savefig("dns_chart.png")
    plt.show()
