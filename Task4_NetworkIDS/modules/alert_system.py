from datetime import datetime
import os

def send_alert(message, logger):
    """Send alert with response action"""
    # Create logs directory if it doesn't exist
    os.makedirs("logs", exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    alert = f"[ALERT] {timestamp} - {message}"
    
    # Display alert
    print(alert)
    print("=" * 60)
    
    # Log to file
    logger.warning(message)
    
    # Response Mechanism: Log to incidents file
    log_incident(message, timestamp)
    
    # Response Mechanism: Console notification
    print(f"[ACTION] Incident recorded at {timestamp}")

def log_incident(message, timestamp):
    """Log incident to a separate file for tracking"""
    # Create logs directory if it doesn't exist
    os.makedirs("logs", exist_ok=True)
    
    incident_file = "logs/incidents.txt"
    
    with open(incident_file, "a", encoding='utf-8') as f:
        f.write(f"{timestamp} - {message}\n")