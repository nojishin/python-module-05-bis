def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import (  # noqa: PLC0415 - avoids circular import
        light_spell_allowed_ingredients,
    )

    allowed = light_spell_allowed_ingredients()
    lowered = ingredients.lower()

    if any(item in lowered for item in allowed):
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
