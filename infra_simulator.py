import json
from pathlib import Path
from jsonschema import ValidationError

from src.logger import logger
from src.machine import Machine
from src.validation import validate_machines

CONFIG_FILE = Path("configs/instances.json")

def get_machines():
    machines = []
    while True:
        name = input("Enter machine name (type 'done' to finish): ").strip()
        if name.lower() == "done":
            break
            
        os_name = input("Enter OS (Ubuntu/CentOS): ").strip()
        cpu = input("Enter CPU (e.g., 2vCPU): ").strip()
        ram = input("Enter RAM (e.g., 4GB): ").strip()

        try:
            machine = Machine(name, os_name, cpu, ram)
            machines.append(machine)
        except ValueError as e:
            logger.warning(f"Rejected input: {e}")

    return machines
    #loops creating machines

def save_machines(machines):
    CONFIG_FILE.parent.mkdir(exist_ok=True)
    data = [m.to_dict() for m in machines]
    try:
        validate_machines(data)
    except ValidationError as e:
        logger.error(f"Config failed schema validation: {e.message}")
        return False
    with open(CONFIG_FILE, "w") as f:
        json.dump(data, f, indent=4)
    logger.info(f"Saved {len(machines)} machine(s) to {CONFIG_FILE}")
    return True
    #saves machines list to instances.json


def provision_machines(machines):
    for m in machines:
        logger.info(f"Provisioning {m.name} ({m.os_name}, {m.cpu}, {m.ram})...")
        logger.info(f"{m.name} provisioned successfully")
        #logs existing machines and for bash

def main():
    logger.info("Provisioning started")
    machines = get_machines()
    if not machines:
        logger.warning("No machines found")
        return
    if not save_machines(machines):
        logger.error("Aborting, failed to validate machines")
        return
    provision_machines(machines)
    logger.info("Provisioning finished")

if __name__ == "__main__":
    main()
