from scapy.all import sniff
from modules.packet_analyzer import analyze_packet

def start_sniffing(logger):
    print("[*] Packet capture started...")

    sniff(prn=lambda pkt: analyze_packet(pkt, logger), store=False)