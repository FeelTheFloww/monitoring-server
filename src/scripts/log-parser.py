import re
from collections import Counter
from datetime import datetime


def parse_log_file(text: str, period: str = "hour", filters: dict = None):
    if filters is None:
        filters = {}

    lines = text.splitlines()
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
        "ALL_LOGS": []
    }
    period_config = {
        "minute": {"count": 60, "seconds": 60, "label": "min"},
        "hour": {"count": 24, "seconds": 3600, "label": "h"},
        "day": {"count": 7, "seconds": 86400, "label": "d"}
    }
    config = period_config.get(period, period_config["hour"])
    ip_counter = Counter()
    ip_pattern = re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')
     # Apache/Nginx common log date pattern: [01/Jan/2020:08:12:14 +0000]
    date_pattern = re.compile(r'\[(\d{2}/[A-Za-z]{3}/\d{4}:\d{2}:\d{2}:\d{2} [+\-]\d{4})\]')
    # Status code after request: ... "GET / HTTP/1.1" 200 1245 ...
    status_code_pattern = re.compile(r'"\s(\d{3})\s')
    # no explicit level tokens in access logs: infer from status code

    errors_timestamps = []
    errors_found = [] # <-- BIEN VÉRIFIER QUE CETTE LISTE EST LÀ
    all_logs = []  # Stocker tous les logs avec leurs métadonnées

    for line in lines:
        log_entry = {
            "message": line,
            "level": None,
            "date": None,
            "status_code": None
        }

        # Extraction de la date
        date_match = date_pattern.search(line)
        if date_match:
            try:
                log_entry["date"] = datetime.strptime(date_match.group(1), "%d/%b/%Y:%H:%M:%S %z")
            except ValueError:
                pass
        # Extraction du code de retour HTTP        
        status_match = status_code_pattern.search(line)
        if status_match:
            log_entry["status_code"] = int(status_match.group(1))
            if 200 <= log_entry["status_code"] < 400:
                log_entry["level"] = "INFO"
            elif 400 <= log_entry["status_code"] < 500:
                log_entry["level"] = "WARN"
            elif log_entry["status_code"] >= 500:
                log_entry["level"] = "ERROR"
       
        all_logs.append(log_entry)
        # Comptage par niveau
        if log_entry["level"] == "INFO":
            stats["INFO"] += 1
        elif log_entry["level"] == "WARN":
            stats["WARN"] += 1
        elif log_entry["level"] == "ERROR":
            stats["ERROR"] += 1
            errors_found.append(line)
            if log_entry["date"]:
                errors_timestamps.append(log_entry["date"])

        ips = ip_pattern.findall(line)
        ip_counter.update(ips)

    # --- Appliquer les filtres ---
    filtered_logs = apply_filters(all_logs, filters)

    # Mettre à jour les statistiques avec les logs filtrés
    filtered_stats = {
        "INFO": sum(1 for log in filtered_logs if log["level"] == "INFO"),
        "WARN": sum(1 for log in filtered_logs if log["level"] == "WARN"),
        "ERROR": sum(1 for log in filtered_logs if log["level"] == "ERROR"),
    }

    stats["LINES"] = len(all_logs)
    stats["INFO"] = filtered_stats["INFO"]
    stats["WARN"] = filtered_stats["WARN"]
    stats["ERROR"] = filtered_stats["ERROR"]

    # --- Remplissage des 5 dernières erreurs avec filtres ---
    filtered_errors = [log["message"] for log in filtered_logs if log["level"] == "ERROR"]
    stats["LAST_ERRORS"] = filtered_errors[-5:][::-1]

    # Stocker tous les logs filtrés
    stats["ALL_LOGS"] = [log["message"] for log in filtered_logs]

    # --- Logique de l'Histogramme (avec filtres) ---
    filtered_error_timestamps = [log["date"] for log in filtered_logs if log["level"] == "ERROR" and log["date"]]
    if filtered_error_timestamps:
        end_time = max(filtered_error_timestamps)
        num_buckets = config["count"]
        buckets = {i: 0 for i in range(num_buckets)}

        for ts in filtered_error_timestamps:
            diff = end_time - ts
            ago = int(diff.total_seconds() // config["seconds"])
            if 0 <= ago < num_buckets:
                buckets[ago] += 1

        for i in range(num_buckets - 1, -1, -1):
            label = f"-{i}{config['label']}" if i > 0 else "Now"
            stats["ERROR_HISTOGRAM"]["labels"].append(label)
            stats["ERROR_HISTOGRAM"]["counts"].append(buckets[i])

    stats["UNIQUE_IPS"] = len(ip_counter)
    stats["TOP_IPS"] = [{"ip": ip, "count": count} for ip, count in ip_counter.most_common(5)]

    # Calculer les plages IP (deux premiers octets)
    ip_range_counter = Counter()
    for line in filtered_logs:
        ips = ip_pattern.findall(line["message"])
        for ip in ips:
            # Extraire les deux premiers octets
            octets = ip.split('.')
            if len(octets) >= 2:
                ip_range = f"{octets[0]}.{octets[1]}.x.x"
                ip_range_counter[ip_range] += 1

    stats["TOP_IP_RANGES"] = [{"range": range_ip, "count": count} for range_ip, count in ip_range_counter.most_common(5)]

    return stats


def apply_filters(logs: list, filters: dict) -> list:
    """Applique les filtres sur la liste des logs"""
    filtered = logs

    # Filtre par niveau de log
    if filters.get("level"):
        levels = filters["level"]
        if isinstance(levels, str):
            levels = [levels]
        filtered = [log for log in filtered if log["level"] in levels]

    # Filtre par date minimale
    if filters.get("min_date"):
        try:
            min_date = datetime.fromisoformat(filters["min_date"])
            filtered = [log for log in filtered if log["date"] and log["date"] >= min_date]
        except (ValueError, TypeError):
            pass

    # Filtre par date maximale
    if filters.get("max_date"):
        try:
            max_date = datetime.fromisoformat(filters["max_date"])
            filtered = [log for log in filtered if log["date"] and log["date"] <= max_date]
        except (ValueError, TypeError):
            pass

    # Filtre par code de retour HTTP
    if filters.get("status_code"):
        status_codes = filters["status_code"]
        if isinstance(status_codes, int):
            status_codes = [status_codes]
        filtered = [log for log in filtered if log["status_code"] in status_codes]

    # Filtre par recherche regex
    if filters.get("search"):
        try:
            pattern = re.compile(filters["search"], re.IGNORECASE)
            filtered = [log for log in filtered if pattern.search(log["message"])]
        except re.error:
            # Si la regex est invalide, ignorer le filtre
            pass

    return filtered
