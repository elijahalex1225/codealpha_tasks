import json
from modules.alert_system import send_alert

# Protocol mapping
PROTOCOL_MAP = {
    1: "ICMP",
    6: "TCP",
    17: "UDP",
    2: "IGMP",
    89: "OSPF"
}

# Load rules once
with open("config/rules.json") as f:
    rules = json.load(f)

def check_rules(packet_info, logger):
    src_ip = packet_info["src"]
    dst_ip = packet_info["dst"]
    protocol = packet_info["protocol"]
    size = packet_info["size"]
    
    # Get protocol name
    proto_name = PROTOCOL_MAP.get(protocol, f"OTHER({protocol})")
    
    # Use ASCII arrow -> instead of Unicode
    arrow = " -> "
    
    # Rule 1: Blocked IP detection
    if src_ip in rules["blocked_ips"]:
        msg = f"BLOCKED IP detected: {src_ip}{arrow}{dst_ip} ({proto_name})"
        send_alert(msg, logger)
    
    # Rule 2: Suspicious port detection (if protocol is TCP or UDP)
    if "sport" in packet_info and protocol in [6, 17]:
        sport = packet_info["sport"]
        if sport in rules["suspicious_ports"]:
            msg = f"SUSPICIOUS PORT: {src_ip}:{sport}{arrow}{dst_ip} ({proto_name})"
            send_alert(msg, logger)
    
    # Rule 3: Large packet detection
    if size > rules["max_packet_size"]:
        msg = f"LARGE PACKET: {src_ip}{arrow}{dst_ip} ({size} bytes, {proto_name})"
        send_alert(msg, logger)
    
    # Rule 4: Small packet detection (possible scanning)
    if size < rules.get("min_packet_size", 40) and protocol == 6:
        msg = f"POSSIBLE SCAN: Small packet from {src_ip} ({size} bytes, {proto_name})"
        send_alert(msg, logger)
    
    # Rule 5: ICMP detection
    if protocol == 1:
        msg = f"ICMP PACKET: {src_ip}{arrow}{dst_ip} ({size} bytes)"
        send_alert(msg, logger)