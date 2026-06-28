from modules.intrusion_rules import check_rules

def analyze_packet(packet, logger):
    """Analyze packet and extract relevant information"""
    try:
        if packet.haslayer("IP"):
            ip = packet["IP"]
            ip_src = ip.src
            ip_dst = ip.dst
            protocol = ip.proto
            size = len(packet)
            
            info = {
                "src": ip_src,
                "dst": ip_dst,
                "protocol": protocol,
                "size": size
            }
            
            # Extract port information for TCP/UDP
            if packet.haslayer("TCP"):
                info["sport"] = packet["TCP"].sport
                info["dport"] = packet["TCP"].dport
                
            elif packet.haslayer("UDP"):
                info["sport"] = packet["UDP"].sport
                info["dport"] = packet["UDP"].dport
            
            # Display packet info in readable format (using ASCII arrow -> instead of Unicode)
            proto_name = {
                1: "ICMP", 6: "TCP", 17: "UDP"
            }.get(protocol, f"Protocol-{protocol}")
            
            port_info = f":{info.get('sport', '?')}" if "sport" in info else ""
            
            # Use ASCII arrow to avoid Unicode issues
            print(f"[+] {proto_name} | {ip_src}{port_info} -> {ip_dst} | Size: {size} bytes")
            
            # Check against rules
            check_rules(info, logger)
            
    except Exception as e:
        print(f"[!] Error analyzing packet: {e}")