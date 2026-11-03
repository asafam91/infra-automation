import re
from src.logger import logger

ALLOWED_OS = ("Ubuntu", "CentOS")

class Machine:
    def __init__(self, name, os_name, cpu, ram):
        self.name = self._validate_name(name)
        self.os_name = self._validate_os(os_name)
        self.cpu = self._validate_cpu(cpu)
        self.ram = self._validate_ram(ram)
        logger.info(f"Machine created: {self.name} ({self.os_name}, {self.cpu}, {self.ram})")

    def _validate_os(self, value):
        if value not in ALLOWED_OS:
            raise ValueError(f"OS must be one of {ALLOWED_OS}, got '{value}'")
        return value
    
    def _validate_name(self, value):
        if not re.fullmatch(r"[a-z0-9-]+", value):
            raise ValueError(f"Invalid name '{value}': must contain lower case letters, numbers and '-' only")
        return value

    def _validate_cpu(self, value):
        if not re.fullmatch(r"\d+vCPU", value):
            raise ValueError(f"Invalid CPU '{value}': must be a number followed by vCPU (e.g., 4vCPU)")
        return value

    def _validate_ram(self, value):
        if not re.fullmatch(r"\d+GB", value):
            raise ValueError(f"Invalid RAM '{value}': must be a number followed by GB (e.g., 4GB)")
        return value

    def to_dict(self):
        return {
            "name": self.name,
            "os": self.os_name,
            "cpu": self.cpu,
            "ram": self.ram,
        }