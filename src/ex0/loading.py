import importlib
import importlib.metadata

REAGENTS = {
    "pandas": "Data manipulation",
    "numpy": "Numerical computation",
}


def main() -> None:
    print()
    print("REAGENT STATUS: Loading reagents...")
    print()

    print("Checking dependencies:")

    missing: list[str] = []

    for name, description in REAGENTS.items():
        try:
            importlib.import_module(name)
            status = "OK"
            version = f" ({importlib.metadata.version(name)})"
            state = "ready"
        except ImportError:
            status = "MISSING"
            version = ""
            state = "unavailable"
            missing.append(name)
        print(f"[{status}] {name}{version} - {description} {state}")
    print()

    print(
        "pip vs Poetry:",
        "  requirements.txt declares what to install; "
        "pip resolves it at install time.",
        "  pyproject.toml declares the same constraints, "
        "and Poetry pins the resolved",
        "  versions in poetry.lock so every install is identical.",
        sep="\n",
    )
    print()

    if missing:
        print(f"Missing reagents: {', '.join(missing)}")
        print(
            "Install them with pip:",
            "  pip install -r ex0/requirements.txt",
            "Or with Poetry:",
            "  cd ex0",
            "  poetry install",
            "  poetry run python loading.py",
            sep="\n",
        )
    else:
        print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()
