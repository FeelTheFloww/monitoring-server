import platform
import subprocess

import psutil

from domain.models import CpuSpecs, RamSpecs


class SpecsService:
    """Service for retrieving CPU and RAM specifications."""

    def get_cpu_specs(self) -> CpuSpecs:
        """Get CPU specifications."""
        processor_name = platform.processor()
        cores = psutil.cpu_count(logical=False)
        frequency = psutil.cpu_freq().current / 1000  # Convert MHz to GHz
        return CpuSpecs(processor_name=processor_name, cores=cores, frequency=frequency)

    def get_ram_frequency(self) -> float:
        """Get RAM frequency in MHz from Windows."""
        try:
            result = subprocess.run(
                ["wmic", "MemoryChip", "get", "Speed"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            lines = result.stdout.strip().split("\n")
            for line in lines[1:]:
                line = line.strip()
                if line.isdigit():
                    return float(line)
            return 0.0
        except Exception:
            return 0.0

    def get_ram_specs(self) -> RamSpecs:
        """Get RAM specifications."""
        frequency = self.get_ram_frequency()
        total = psutil.virtual_memory().total / (1024**3)  # Convert bytes to GB
        return RamSpecs(frequency=frequency, total=total)
