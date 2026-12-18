import os
import site
import sys


def is_venv_active() -> bool:
    return sys.prefix != sys.base_prefix


def show_sealed() -> None:
    print()
    print("LABORATORY STATUS: The laboratory is sealed")
    print()

    print(f"Current Python: {sys.executable}")
    name = os.path.basename(sys.prefix)
    print(f"Virtual Environment: {name}")
    print(f"Environment Path: {sys.prefix}")
    print()

    print(
        "SUCCESS: You are working in an isolated environment!",
        "Safe to install reagents without affecting",
        "the global system.",
        sep="\n",
    )
    print()

    print("Reagent installation path:")
    print(site.getsitepackages()[0])


def show_open() -> None:
    print()
    print("LABORATORY STATUS: You are working in the open")
    print()

    print(f"Current Python: {sys.executable}")
    print("Virtual Environment: None detected")
    print()

    print(
        "WARNING: You are in the global environment!",
        "Every reagent you install here leaks into the whole system.",
        sep="\n",
    )
    print()

    print("Reagent installation path:")
    print(site.getsitepackages()[0])
    print()

    print(
        "To seal the laboratory, run:",
        "python3 -m venv lab_env",
        "source lab_env/bin/activate # On Unix",
        "lab_env\\Scripts\\activate # On Windows",
        sep="\n",
    )
    print()

    print("Then run this program again.")


def main() -> None:
    if is_venv_active():
        show_sealed()
    else:
        show_open()


if __name__ == "__main__":
    main()
