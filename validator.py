def validate_config(config):

    if not isinstance(config, dict):
        return False

    required_keys = {"service_name", "env", "port"}
    if not required_keys.issubset(config.keys()):
        return False

    if not isinstance(config["service_name"], str) or not config["service_name"].strip():
        return False

    if config["env"] not in {"dev", "staging", "prod"}:
        return False

    port = config["port"]
    if not isinstance(port, int) or not (1 <= port <= 65535):
        return False

    return True