import json
import subprocess
from pathlib import Path

from jsonschema import ValidationError

from src.logger import logger
from src.machine import Machine
from src.validation import validate_machines

BASE_DIR = Path(__file__).resolve().parent
SETUP_SCRIPT = BASE_DIR / "scripts" / "setup_nginx.sh"
CONFIG_FILE = BASE_DIR / "configs" / "instances.json"

def get_machines(): #loops creating machines
    machines = []
    names = set()
    while True:
        name = input("Enter machine name (type 'done' to finish): ").strip()
        if name.lower() == "done":
            break
        if name in names:  # checks for duplicates
            logger.warning(f"Rejected input: machine '{name}' already exists")
            continue

        os_name = input("Enter OS (Ubuntu/CentOS): ").strip()
        cpu = input("Enter CPU (e.g., 2vCPU): ").strip()
        ram = input("Enter RAM (e.g., 4GB): ").strip()

        try:
            machine = Machine(name, os_name, cpu, ram)
            machines.append(machine)
            names.add(name)           
        except ValueError as e:
            logger.warning(f"Rejected input: {e}")

    return machines
    
def save_machines(machines): #saves machines list to instances.json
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

def run_setup_script(machine_name): #runs the bash script for machine
    if not SETUP_SCRIPT.exists():
        logger.error(f"Setup script not found: {SETUP_SCRIPT}")
        return False
    
    logger.info(f"Running setup script for {machine_name}")
    try:
        subprocess.run(["bash", str(SETUP_SCRIPT)], check=True, cwd=BASE_DIR)
    except subprocess.CalledProcessError as e:
        logger.error(f"Setup script failed for {machine_name} (exit code {e.returncode})")
        return False
    
    logger.info(f"Nginx Setup successful for {machine_name}")
    return True

def provision_machines(machines): #logs existing machines and runs nginx setup for every machine
    failed = 0
    for m in machines:
        logger.info(f"Provisioning {m.name} ({m.os_name}, {m.cpu}, {m.ram})...")
        if run_setup_script(m.name):
            logger.info(f"{m.name} provisioned successfully")
        else:
            logger.error(f"{m.name} provisioning failed")
            failed += 1
    logger.info(f"Provisioned {len(machines) - failed}/{len(machines)} machine(s)")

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
