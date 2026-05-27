"""
API route for top processes by CPU or RAM usage.
"""
import psutil
from fastapi import APIRouter, Query

router = APIRouter()


@router.get("/top")
def get_top_processes(
    limit: int = Query(default=10, ge=1, le=50),
    sort: str = Query(default="cpu", pattern="^(cpu|ram)$"),
):
    """
    Return the top N processes sorted by CPU or RAM usage.

    Query params:
        limit: number of processes to return (1-50, default 10)
        sort:  'cpu' or 'ram' (default 'cpu')

    Returns:
        list of dicts with pid, name, cpu_percent, ram_percent, status
    """
    procs = []
    for p in psutil.process_iter(["pid", "name", "cpu_percent", "memory_percent", "status"]):
        try:
            info = p.info
            procs.append({
                "pid": info["pid"],
                "name": info["name"] or "",
                "cpu_percent": round(info["cpu_percent"] or 0.0, 1),
                "ram_percent": round(info["memory_percent"] or 0.0, 2),
                "status": info["status"] or "",
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    key = "ram_percent" if sort == "ram" else "cpu_percent"
    procs.sort(key=lambda x: x[key], reverse=True)
    return procs[:limit]
