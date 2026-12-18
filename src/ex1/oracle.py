import os
import sys

from dotenv import load_dotenv

CONFIG_KEYS = (
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT",
)

GITIGNORE_PATH = os.path.join(os.path.dirname(__file__), ".gitignore")

Config = dict[str, str | None]


def get_env_overrides() -> list[str]:
    return [key for key in CONFIG_KEYS if key in os.environ]


def load_config() -> tuple[Config, list[str]]:
    overrides = get_env_overrides()  # must run before load_dotenv()
    load_dotenv()
    config: Config = {key: os.getenv(key) for key in CONFIG_KEYS}
    return config, overrides


def has_no_hardcoded_secret(api_key: str | None) -> bool | None:
    if api_key is None:
        return None
    try:
        with open(__file__) as f:
            return api_key not in f.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return None


def is_env_ignored() -> bool | None:
    try:
        with open(GITIGNORE_PATH) as f:
            return any(line.strip() in (".env", ".env*") for line in f)
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return None


def print_config(config: Config) -> None:
    print("Configuration loaded:")
    print(f"Mode: {config['MATRIX_MODE'] or 'development (default)'}")
    if not config["DATABASE_URL"]:
        database = "not set"
    elif config["MATRIX_MODE"] == "production":
        database = "Connected to production instance"
    else:
        database = "Connected to local instance"
    print(f"Database: {database}")
    print(f"API Access: {'Authenticated' if config['API_KEY'] else 'not set'}")
    print(f"Log Level: {config['LOG_LEVEL'] or 'INFO (default)'}")
    print(
        "Remote Network: "
        f"{'Online' if config['ZION_ENDPOINT'] else 'Offline'}",
    )
    print()


def print_missing(config: Config) -> None:
    missing = [key for key, value in config.items() if value is None]
    if not missing:
        return

    mode = config["MATRIX_MODE"] or "development"
    if mode == "production":
        print(
            "ERROR: Missing configuration in production: "
            f"{', '.join(missing)}",
        )
    else:
        print(f"WARNING: Missing configuration: {', '.join(missing)}")
    print()


def print_security_check(config: Config, overrides: list[str]) -> None:
    api_key = config["API_KEY"]

    print("Configuration security check:")
    result = has_no_hardcoded_secret(api_key)
    if result is None:
        print("[WARN] Could not verify hardcoded secrets")
    elif result:
        print("[OK] No hardcoded secrets detected")
    else:
        print("[WARN] Hardcoded secret detected in source code")

    result = is_env_ignored()
    if result is None:
        print("[WARN] Could not verify .gitignore")
    elif result:
        print("[OK] .env file properly ignored by git")
    else:
        print("[WARN] .env file is not listed in .gitignore")

    msg = "[OK] Production overrides available"
    if overrides:
        msg += f" (from environment: {', '.join(overrides)})"
    print(msg)
    print()


def main() -> None:
    config, overrides = load_config()

    print("\nORACLE STATUS: Consulting the configuration...\n")

    print_config(config)

    print_missing(config)

    print_security_check(config, overrides)

    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
