import platform
import subprocess

import psutil

from domain.models import CpuSpecs, RamSpecs


def _read_processor_name() -> str:
    """
    Return a human-readable processor model name.

    Strategy:
      1. On Linux, parse the first 'model name' line of /proc/cpuinfo.
         `/proc/cpuinfo` is exposed inside Docker containers by default,
         so this works whether the agent runs on the host or in a container.
      2. Fall back to platform.processor() for non-Linux hosts (Windows/macOS).
      3. Return an empty string if nothing usable can be found — the
         dashboard treats that as "—".
    """
    try:
        with open("/proc/cpuinfo", "r", encoding="utf-8") as f:
            for line in f:
                if line.lower().startswith("model name"):
                    _, _, value = line.partition(":")
                    return value.strip()
    except OSError:
        pass

    try:
        name = platform.processor() or ""
        return name.strip()
    except Exception:
        return ""


class SpecsService:
    """Service for retrieving CPU and RAM specifications."""

    def get_cpu_specs(self) -> CpuSpecs:
        """Get CPU specifications."""
        processor_name = _read_processor_name()
        cores = psutil.cpu_count(logical=False)
        frequency = psutil.cpu_freq().current / 1000  # Convert MHz to GHz
        return CpuSpecs(processor_name=processor_name, cores=cores, frequency=frequency)

    def get_ram_frequency(self) -> float:
        """Get RAM frequency in MHz from Linux or Windows."""
        # Try Linux method with dmidecode (most common on servers)
        try:
            result = subprocess.run(
                ["dmidecode", "-t", "memory"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            if result.returncode == 0:
                for line in result.stdout.split("\n"):
                    if "Speed:" in line:
                        # Extract number from "Speed: 3200 MT/s"
                        parts = line.split()
                        for part in parts:
                            if part.isdigit():
                                return float(part)
        except Exception:
            pass

        # Try Windows method with wmic as fallback
        try:
            result = subprocess.run(
                ["wmic", "MemoryChip", "get", "Speed"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            if result.returncode == 0:
                lines = result.stdout.strip().split("\n")
                for line in lines[1:]:
                    line = line.strip()
                    if line.isdigit():
                        return float(line)
        except Exception:
            pass

        return 0.0

    def get_ram_specs(self) -> RamSpecs:
        """Get RAM specifications."""
        frequency = self.get_ram_frequency()
        total = psutil.virtual_memory().total / (1024**3)  # Convert bytes to GB
        return RamSpecs(frequency=frequency, total=total)
