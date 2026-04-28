from collections import Counter
from datetime import datetime
from apache_log_parser import make_parser

def parse_log_file(text: str, period: str = "hour", filters: dict = None):
    if filters is None:
        filters = {}

    lines = text.splitlines()

    parser = make_parser("%h %l %u %t \"%r\" %s %b \"%{Referer}i\" \"%{User-Agent}i\"")
    stats = {
        "LINES": len(lines),
        "INFO": 0,
        "WARN": 0,
        "ERROR": 0,
        "UNIQUE_IPS": 0,
        "TOP_IPS": [],
        "TOP_IP_RANGES": [],
        "LAST_ERRORS": [],
        "ERROR_HISTOGRAM": {"labels": [], "counts": []},
    }

    all_logs = []  # Stocker tous les logs avec leurs métadonnées
    ip_counter = Counter()
    page_counter = Counter()
    errors_timestamps = []

    for line in lines:
        try: 
            parsed = parser(line)
            status = int(parsed.get("status", 0))
            log_entry = {
                "message": line,
                "ip": parsed.get("remote_host"),
                "method": parsed.get("request_method"),
                "path": parsed.get("request_url"),
                "status_code": status,
                "level": "INFO" if 200 <= status < 400 else "WARN" if 400 <= status < 500 else "ERROR",
            }

            all_logs.append(log_entry)
            # Comptage par niveau
            if log_entry["level"] == "INFO":
                stats["INFO"] += 1
            elif log_entry["level"] == "WARN":
                stats["WARN"] += 1
            elif log_entry["level"] == "ERROR":
                stats["ERROR"] += 1
                errors_timestamps.append(datetime.now())

            if log_entry["ip"]:
                ip_counter[log_entry["ip"]] += 1
            if log_entry["path"]:
                page_counter[log_entry["path"]] += 1

        except Exception as e:
            pass
        
    # --- Appliquer les filtres ---
    stats["UNIQUE_IPS"] = len(ip_counter)
    stats["TOP_IPS"] = ip_counter.most_common(5)
    stats["TOP_IP_RANGES"] = Counter(ip.rsplit('.', 1)[0] for ip in ip_counter).most_common(5)
    filtered_logs = [log for log in all_logs if log["level"] == "ERROR"]
    stats["LAST_ERRORS"] = sorted(errors_timestamps, reverse=True)[:5]

    return stats

