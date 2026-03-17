import json
import sys
from validator import validate_config

with open("config.json") as f:
    config = json.load(f)

if not validate_config(config):
    print("CONFIG VALIDATION FAILED")
    sys.exit(1)

print("CONFIG VALIDATION PASSED")