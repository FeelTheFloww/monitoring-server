from collections import Counter

from apache_log_parser import make_parser

LOG_FORMAT = "%h %l %u %t \"%r\" %s %b \"%{Referer}i\" \"%{User-Agent}i\""


def _get_level(status: int) -> str:
    if 200 <= status < 400:
        return "INFO"
    if status == 404:
        return "NOT_FOUND"
    if 400 <= status < 500:
        return "WARN"
    return "ERROR"


def parse_log_file(text: str):
    """
    Parse an Apache/Nginx access log and return webshop-relevant metrics:

    - UNIQUE_IPS       : number of distinct visitor IPs
    - TOP_IPS          : top 10 IPs by visit count [(ip, count), ...]
    - TOP_PAGES        : top 10 most visited pages [(path, count), ...]
    - NOT_FOUND_COUNT  : total number of 404 errors
    - TOP_404_PAGES    : top 10 pages that triggered a 404 [(path, count), ...]
    - INFO / WARN / ERROR: counts per HTTP status category
    - LINES            : total number of log lines
    """
    parser = make_parser(LOG_FORMAT)

    ip_counter = Counter()
    page_counter = Counter()
    not_found_counter = Counter()

    stats = {"LINES": 0, "INFO": 0, "WARN": 0, "ERROR": 0}

    for line in text.splitlines():
        if not line.strip():
            continue
        stats["LINES"] += 1
        try:
            parsed = parser(line)
            status = int(parsed.get("status", 0))
            ip = parsed.get("remote_host", "")
            path = parsed.get("request_url", "")
            level = _get_level(status)

            if level == "NOT_FOUND":
                stats["WARN"] += 1
                if path:
                    not_found_counter[path] += 1
            else:
                stats[level] += 1

            if ip:
                ip_counter[ip] += 1
            if path:
                page_counter[path] += 1

        except Exception:
            pass

    stats["UNIQUE_IPS"] = len(ip_counter)
    stats["TOP_IPS"] = ip_counter.most_common(10)
    stats["TOP_PAGES"] = page_counter.most_common(10)
    stats["NOT_FOUND_COUNT"] = sum(not_found_counter.values())
    stats["TOP_404_PAGES"] = not_found_counter.most_common(10)

    return stats

