"""This module defines an exemple of test"""
import pytest
from fastapi.testclient import TestClient

from monitor import CpuMonitorTask, RamMonitorTask
from server import app


class CpuMonitorTaskFake(CpuMonitorTask):
    """
    Monitor class to mock the real monitor
    Instead of using the real monitor that fetch data on the host
    we use a monitor that provide "fake" values to control the output
    and make deterministic test (deterministic = repeatable and known values)
    """
    interval: int = 0
    cpu_percent: list[float] = ["10", "12"]
    num_cores: int = 3

    def __init__(self):
        pass

    def monitor(self):
        pass

class RamMonitorTaskFake(RamMonitorTask):
    """
    Monitor class to mock the real monitor
    Instead of using the real monitor that fetch data on the host
    we use a monitor that provide "fake" values to control the output

    and make deterministic test (deterministic = repeatable and known values)
    """
    interval: int = 0
    ram_percent: float = 45.5
    total_giga: int = 16

    def __init__(self):
        pass

    def monitor(self):
        pass



@pytest.fixture
def fake_client():
    with TestClient(app) as client:
        yield client


def test_health(fake_client):
    response = fake_client.get("/health")
    assert response.status_code == 200


def test_get_cpu_usage(fake_client):
    # backup of the existing monitortask to restore it after the test
    save_app = app.state.cpumonitortask
    # use fake monitor to have deterministic values
    app.state.cpumonitortask = CpuMonitorTaskFake()
    response = fake_client.get("/metrics/v1/cpu/usage")
    assert response.status_code == 200
    assert response.json() == [{"id": 0, "usage": "10"}, {"id": 1, "usage": "12"}]
    # restore monitortask for next test
    app.state.cpumonitortask = save_app


def test_get_cpu_core(fake_client):
    response = fake_client.get("/metrics/v1/cpu/core")
    # we can test types but not values because they will change at each test.
    assert response.status_code == 200
    assert isinstance(response.json()["number"], int)

def test_ram_usage(fake_client):
    save_app = app.state.rammonitortask
    app.state.rammonitortask = RamMonitorTaskFake()

    response = fake_client.get("/metrics/v1/ram/usage")

    assert response.status_code == 200
    assert response.json() == {"usage": '45.5%'}

    app.state.rammonitortask = save_app

def test_get_ram_giga(fake_client):
    response = fake_client.get("/metrics/v1/ram/giga")
    # we can test types but not values because they will change at each test.
    assert response.status_code == 200
    assert isinstance(response.json()["number"], int)


def test_get_disk_usage(fake_client):
    response = fake_client.get("/metrics/v1/disk/usage")

    assert response.status_code == 200

    data = response.json()
    assert "total" in data
    assert "used" in data
    assert "free" in data
    assert "percent" in data

    assert isinstance(data["total"], float)
    assert isinstance(data["used"], float)
    assert isinstance(data["free"], float)
    assert isinstance(data["percent"], float)
    assert data["unit"] == "GB"


def test_get_network_traffic(fake_client):
    response = fake_client.get("/metrics/v1/network/traffic")

    assert response.status_code == 200

    data = response.json()
    assert "bytes_sent" in data
    assert "bytes_recv" in data
    assert "packets_sent" in data
    assert "packets_recv" in data
    assert "bytes_unit" in data
    assert "packets_unit" in data

    assert isinstance(data["bytes_sent"], (int, float))
    assert isinstance(data["bytes_recv"], (int, float))
    assert isinstance(data["packets_sent"], int)
    assert isinstance(data["packets_recv"], int)
    assert data["bytes_unit"] == "Mbit"
    assert data["packets_unit"] == "packets"

def test_get_cpu_specs(fake_client):
    response = fake_client.get("/metrics/v1/cpu/specs")
    assert response.status_code == 200
    data = response.json()
    assert "processor_name" in data
    assert "cores" in data
    assert "frequency" in data
    assert isinstance(data["cores"], int)
    assert isinstance(data["frequency"], float)


def test_get_ram_specs(fake_client):
    response = fake_client.get("/metrics/v1/ram/specs")
    assert response.status_code == 200
    data = response.json()
    assert "frequency" in data
    assert "total" in data
    assert isinstance(data["frequency"], (int, float))
    assert isinstance(data["total"], float)


def test_get_system_info(fake_client):
    response = fake_client.get("/metrics/v1/system/info")
    assert response.status_code == 200
    data = response.json()
    assert "nickname" in data
    assert "hostname" in data
    assert "ip" in data
    assert "health" in data
    assert isinstance(data["health"], bool)


def test_get_nickname(fake_client):
    response = fake_client.get("/metrics/v1/system/nickname")
    assert response.status_code == 200
    assert "nickname" in response.json()


def test_get_hostname(fake_client):
    response = fake_client.get("/metrics/v1/system/hostname")
    assert response.status_code == 200
    assert "hostname" in response.json()


def test_get_ip(fake_client):
    response = fake_client.get("/metrics/v1/system/ip")
    assert response.status_code == 200
    assert "ip" in response.json()


def test_get_health(fake_client):
    response = fake_client.get("/metrics/v1/system/health")
    assert response.status_code == 200
    data = response.json()
    assert "health" in data
    assert isinstance(data["health"], bool)


def test_get_cpu_history(fake_client):
    # Add some test data to the historical service
    historical_service = app.state.historical_metrics_service
    for i in range(10):
        historical_service.add_cpu_metric(10.0 + i)

    response = fake_client.get("/metrics/v1/cpu/history")
    assert response.status_code == 200
    data = response.json()
    assert "metric_type" in data
    assert data["metric_type"] == "cpu"
    assert "data" in data
    assert "count" in data
    assert data["count"] > 0
    assert len(data["data"]) == data["count"]


def test_get_ram_history(fake_client):
    # Add some test data to the historical service
    historical_service = app.state.historical_metrics_service
    for i in range(10):
        historical_service.add_ram_metric(50.0 + i)

    response = fake_client.get("/metrics/v1/ram/history")
    assert response.status_code == 200
    data = response.json()
    assert "metric_type" in data
    assert data["metric_type"] == "ram"
    assert "data" in data
    assert "count" in data
    assert data["count"] > 0
    assert len(data["data"]) == data["count"]


def test_get_cpu_history_with_limit(fake_client):
    response = fake_client.get("/metrics/v1/cpu/history?limit=5")
    assert response.status_code == 200
    data = response.json()
    assert data["count"] <= 5


def test_get_ram_history_with_limit(fake_client):
    response = fake_client.get("/metrics/v1/ram/history?limit=5")
    assert response.status_code == 200
    data = response.json()
    assert data["count"] <= 5


def test_wordpress_stats_no_file(fake_client, monkeypatch):
    """When the log file does not exist, the endpoint returns zero-filled stats."""
    monkeypatch.setenv("APACHE_LOG_PATH", "/nonexistent/path/access.log")
    response = fake_client.get("/logs/wordpress/stats")
    assert response.status_code == 200
    data = response.json()
    assert data["UNIQUE_IPS"] == 0
    assert data["INFO"] == 0
    assert data["ERROR"] == 0
    assert data["TOP_IPS"] == []
    assert data["TOP_PAGES"] == []
    assert data["LAST_ERRORS"] == []


def test_wordpress_stats_with_sample_log(fake_client, monkeypatch, tmp_path):
    """When a valid log file is provided, the endpoint returns parsed stats."""
    import os
    sample_log = os.path.join(
        os.path.dirname(__file__), "..", "scripts", "logs", "wordpress.log"
    )
    monkeypatch.setenv("APACHE_LOG_PATH", os.path.abspath(sample_log))
    response = fake_client.get("/logs/wordpress/stats")
    assert response.status_code == 200
    data = response.json()
    assert data["LINES"] > 0
    assert data["UNIQUE_IPS"] > 0
    assert isinstance(data["TOP_IPS"], list)
    assert isinstance(data["TOP_PAGES"], list)
    assert isinstance(data["LAST_ERRORS"], list)
