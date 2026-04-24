"""This module defines an exemple of test"""
import threading
import pytest
from fastapi.testclient import TestClient
from server import app
from monitor import CpuMonitorTask
from monitor import RamMonitorTask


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
    ram_percent: list[float] = ["10", "12", "50"]
    num_giga: int = 3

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
    # backup of the existing monitortask to restore it after the test
    save_app = app.state.rammonitortask
    # use fake monitor to have deterministic values
    app.state.rammonitortask = RamMonitorTaskFake()
    response = fake_client.get("/metrics/v1/ram/usage")
    assert response.status_code == 200
    assert response.json() == [{"id": 0, "usage": "10"}, {"id": 1, "usage": "12"}, {"id": 2, "usage": "50"}]
    # restore monitortask for next test
    app.state.rammonitortask = save_app

def test_get_ram_giga(fake_client):
    response = fake_client.get("/metrics/v1/ram/giga")
    # we can test types but not values because they will change at each test.
    assert response.status_code == 200
    assert isinstance(response.json()["number"], int)