# infra-automation

Python CLI tool that simulates VM provisioning. It takes machine definitions from the user, validates them, saves them to `configs/instances.json`, and runs a Bash script that installs Nginx. Everything is logged to `logs/provisioning.log`.

Provisioning is mocked for now.

## Structure

```
infra-automation/
├── infra_simulator.py      # Entry point
├── src/
│   ├── __init__.py         # Marks src/ as a package
│   ├── logger.py           # Shared logger
│   ├── machine.py          # Machine class + input validation
│   └── validation.py       # jsonschema check before saving
├── scripts/setup_nginx.sh  # Installs and starts Nginx
├── configs/                # instances.json (generated)
└── logs/                   # provisioning.log (generated)
```

## Setup

Requires Linux with `apt` (Ubuntu/WSL), Python 3.10+ and `sudo`.

```bash
git clone https://github.com/asafam91/infra-automation.git
cd infra-automation
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

From the project root:

```bash
python infra_simulator.py
```

Enter machines one by one, and type `done` to finish. Valid input: name with lowercase letters, numbers and `-`, OS `Ubuntu` or `CentOS`, CPU like `2vCPU`, RAM like `4GB`.

## Example output

```
Enter machine name (type 'done' to finish): web-1
Enter OS (Ubuntu/CentOS): Ubuntu
Enter CPU (e.g., 2vCPU): 2vCPU
Enter RAM (e.g., 4GB): 4GB
2026-11-03 20:07:32 - INFO - Machine created: web-1 (Ubuntu, 2vCPU, 4GB)
Enter machine name (type 'done' to finish): Web 2
...
2026-11-03 20:08:14 - WARNING - Rejected input: Invalid 'Web 2': must contain lower case letters, numbers and '-' only
Enter machine name (type 'done' to finish): done
2026-11-03 20:08:44 - INFO - Saved 1 machine(s) to /home/asaf/infra-automation/configs/instances.json
2026-11-03 20:08:44 - INFO - Provisioning web-1 (Ubuntu, 2vCPU, 4GB)...
2026-11-03 20:08:44 - INFO - Nginx already installed, skipping installation
2026-11-03 20:08:53 - INFO - web-1 provisioned successfully
2026-11-03 20:08:54 - INFO - Provisioning finished
```

## Limitations

- No real machines are created yet.
- The setup script runs locally and uses `apt`, so it doesn't reflect the chosen OS.
