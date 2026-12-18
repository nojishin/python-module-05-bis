def main() -> None:
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    from alchemy.grimoire.dark_spellbook import (  # noqa: PLC0415 - on purpose
        dark_spell_record,
    )

    print(dark_spell_record("Nightmare", "Bats, arsenic and shadow"))


if __name__ == "__main__":
    main()
