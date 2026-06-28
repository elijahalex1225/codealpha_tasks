from modules.packet_capture import start_sniffing
from modules.logger import setup_logger
import os
import sys

def main():
    print("\n" + "="*60)
    print("  NETWORK INTRUSION DETECTION SYSTEM")
    print("="*60)
    print("CodeAlpha Cyber Security Internship")
    print("="*60)
    
    # Create logs directory if it doesn't exist
    os.makedirs("logs", exist_ok=True)
    
    # Check if running with admin privileges
    if os.name == 'nt':  # Windows
        try:
            import ctypes
            if not ctypes.windll.shell32.IsUserAnAdmin():
                print("\n[!] Please run as Administrator on Windows")
                print("[!] Right-click and select 'Run as administrator'")
                sys.exit(1)
        except:
            pass
    else:  # Linux/Mac
        if os.geteuid() != 0:
            print("\n[!] Please run with sudo on Linux/Mac")
            print("[!] Use: sudo python3 main.py")
            sys.exit(1)
    
    print("\n[*] Setting up logger...")
    logger = setup_logger()
    
    print("[*] Loading detection rules...")
    with open("config/rules.json", "r") as f:
        import json
        rules = json.load(f)
    print(f"[✓] Rules loaded: {len(rules)} rules configured")
    
    print("\n[*] Starting packet capture...")
    print("[*] Press Ctrl+C to stop")
    print("-"*60 + "\n")
    
    try:
        start_sniffing(logger)
    except KeyboardInterrupt:
        print("\n\n[*] IDS stopped by user")
        print("[✓] Logs saved to logs/alerts.log")
        print("[✓] Incidents saved to logs/incidents.txt")
    
if __name__ == "__main__":
    main()