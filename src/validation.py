from jsonschema import validate

MACHINE_SCHEMA = {
    "type": "array",
    "items": {
        "type": "object",
        "properties": {
            "name": {"type": "string", "pattern": "^[a-z0-9-]+$"},
            "os":   {"type": "string", "enum": ["Ubuntu", "CentOS"]},
            "cpu":  {"type": "string", "pattern": "^[0-9]+vCPU$"},
            "ram":  {"type": "string", "pattern": "^[0-9]+GB$"},
        },
        "required": ["name", "os", "cpu", "ram"],
        "additionalProperties": False,
    },
}


def validate_machines(data):
    validate(instance=data, schema=MACHINE_SCHEMA)