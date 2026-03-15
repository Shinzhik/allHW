from scapy.all import sniff, wrpcap

packets = []


def add_packet(packet):
    packets.append(packet)
    print(packet.summary())


print("Начался перехват HTTP-трафика")
print("Открой сайт, сделай несколько действий и потом останови программу через Ctrl + C")

try:
    sniff(filter="tcp port 80", prn=add_packet, store=False)
except KeyboardInterrupt:
    print("\nПерехват остановлен")

if packets:
    wrpcap("traffic_capture.pcap", packets)
    print("Файл traffic_capture.pcap сохранен")
else:
    print("Пакетов не было")
