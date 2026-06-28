from scapy.all import sniff, IP, TCP, UDP, ICMP, ARP, Raw
from datetime import datetime
import json
import time


packets = []
# Limit number of packets to capture (for testing  demo)
MAX_PACKETS = 50


def extract_payload(packet):
   
    if Raw not in packet:
        return "N/A"
    
    try:
        payload = packet[Raw].load
        
        # Try converting payload to readable text (UTF-8)
        try:
            decoded = payload.decode("utf-8", errors="ignore")
            
            printable = sum(1 for c in decoded if c.isprintable() or c in '\n\r\t ')
            
           
            if printable / max(len(decoded), 1) > 0.5:
                return decoded[:80]
        except:
            pass
        
       
        return payload.hex()[:80]
    
    except:
        return "N/A"


def process_packet(packet):
    """
    This function runs every time a packet is captured.
    It extracts useful info and prints it nicely.
    """

    global last_time

    # Add small delay so output is readable (not too fast)
    current_time = time.time()
    if current_time - last_time < 0.1:
        time.sleep(0.1 - (current_time - last_time))
    last_time = time.time()

    # Basic structure to store packet information
    packet_info = {
        "time": datetime.now().strftime("%H:%M:%S"),
        "src": "N/A",
        "dst": "N/A",
        "proto": "Unknown",
        "ports": "N/A",
        "size": len(packet),
        "payload": "N/A"
    }

    # ---------------- ARP PACKETS ----------------
    if ARP in packet:
        packet_info["proto"] = "ARP"
        packet_info["src"] = packet[ARP].hwsrc
        packet_info["dst"] = packet[ARP].hwdst

        print("\n" + "=" * 60)
        print(f"Packet #{len(packets) + 1}")
        print("Protocol : ARP")
        print(f"Source   : {packet_info['src']}")
        print(f"Destination : {packet_info['dst']}")
        print(f"Size     : {packet_info['size']} bytes")

        packets.append(packet_info)
        return

    # ---------------- IP PACKETS ----------------
    if IP in packet:
        packet_info["src"] = packet[IP].src
        packet_info["dst"] = packet[IP].dst

        # Check transport layer protocol
        if TCP in packet:
            packet_info["proto"] = "TCP"
            packet_info["ports"] = f"{packet[TCP].sport} → {packet[TCP].dport}"

        elif UDP in packet:
            packet_info["proto"] = "UDP"
            packet_info["ports"] = f"{packet[UDP].sport} → {packet[UDP].dport}"

        elif ICMP in packet:
            packet_info["proto"] = "ICMP"

        # Get payload (data inside packet)
        packet_info["payload"] = extract_payload(packet)

        print("\n" + "=" * 60)
        print(f"Packet #{len(packets) + 1}")
        print(f"IP       : {packet_info['src']} → {packet_info['dst']}")
        print(f"Protocol : {packet_info['proto']}")
        print(f"Ports    : {packet_info['ports']}")
        print(f"Size     : {packet_info['size']} bytes")
        print(f"Payload  : {packet_info['payload']}")

        packets.append(packet_info)


def main():
    """
    Main function Starts packet capture Stops after MAX_PACKETS Saves results into JSON file
    """

    global last_time
    last_time = time.time()

    print("=" * 60)
    print("        BASIC NETWORK SNIFFER (STUDENT PROJECT)")
    print("=" * 60)

    # Start sniffing network packets
    sniff(
        prn=process_packet,   
        count=MAX_PACKETS,    
        store=False           
    )

    # Save captured data into a JSON file
    with open("packets.json", "w") as f:
        json.dump(packets, f, indent=4)

    print("\n" + "=" * 60)
    print("Capture Complete..............!")
    print(f"Total  Captured: {len(packets)}  packets")


# Entry point of the program
if __name__ == "__main__":
    main()