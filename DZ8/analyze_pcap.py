from scapy.all import rdpcap, TCP, Raw
import gzip


def decode_data(data):
    try:
        return data.decode("utf-8", errors="ignore")
    except:
        return str(data)


def unpack_gzip(data):
    try:
        return gzip.decompress(data)
    except:
        return data


def is_http(packet):
    if packet.haslayer(TCP) and packet.haslayer(Raw):
        data = bytes(packet[Raw].load)
        if data.startswith(b"GET") or data.startswith(b"POST") or data.startswith(b"HTTP/"):
            return True
    return False


def check_xss(text):
    words = ["<script>", "</script>", "alert(", "onerror=", "<img", "javascript:"]
    found = []

    text = text.lower()

    for word in words:
        if word.lower() in text:
            found.append(word)

    return found


packets = rdpcap("traffic_capture.pcap")
print("Всего пакетов:", len(packets))
print()

number = 0

for packet in packets:
    if is_http(packet):
        number += 1
        raw_data = bytes(packet[Raw].load)
        raw_data = unpack_gzip(raw_data)
        text = decode_data(raw_data)

        print("Пакет", number)
        print(text[:800])

        found = check_xss(text)
        if found:
            print("Похоже на XSS, найдено:")
            for item in found:
                print(item)

        print("-" * 40)

print("HTTP-пакетов найдено:", number)
