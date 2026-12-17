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


def has_no_hardcoded_secret(api_key: str | None) -> bool | None:
    if api_key is None:
        return True
    try:
        with open(__file__) as f:
            return api_key not in f.read()
    except (OSError, UnicodeDecodeError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return None


def get_env_overrides() -> list[str]:
    return [key for key in CONFIG_KEYS if key in os.environ]


def main() -> None:

    overrides = get_env_overrides()
    load_dotenv()
    config: dict[str, str | None] = {}
    missing: list[str] = []
    for key in CONFIG_KEYS:
        value = os.getenv(key)
        config[key] = value
        if value is None:
            missing.append(key)

    print()
    print("ORACLE STATUS: Consulting the configuration...")
    print()

    print("Configuration loaded:")
    print(f"Mode: {config['MATRIX_MODE'] or 'development (default)'}")
    msg = (
        "Connected to local instance" if config["DATABASE_URL"] else "not set"
    )
    print(f"Database: {msg}")
    print(f"API Access: {'Authenticated' if config['API_KEY'] else 'not set'}")
    print(f"Log Level: {config['LOG_LEVEL'] or 'not set'}")
    print(
        "Remote Network: "
        f"{'Online' if config['ZION_ENDPOINT'] else 'Offline'}",
    )
    print()

    mode = config["MATRIX_MODE"] or "development"
    api_key = config["API_KEY"]
    if missing:
        if mode == "production":
            print(
                "ERROR: Missing configuration in production: "
                f"{', '.join(missing)}",
            )
        else:
            print(f"WARNING: Missing configuration: {', '.join(missing)}")
        print()

    print("Configuration security check:")
    result = has_no_hardcoded_secret(api_key)
    if result is None:
        print("[WARN] Could not verify hardcoded secrets")
    elif result:
        print("[OK] No hardcoded secrets detected")
    else:
        print("[WARN] Hardcoded secret detected in source code")

    msg = "[OK] Production overrides available"
    if overrides:
        msg += f" (from environment: {', '.join(overrides)})"
    print(msg)


if __name__ == "__main__":
    main()
