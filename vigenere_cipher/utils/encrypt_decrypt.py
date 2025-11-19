def validate_text(text: str, abeceda: list[str]) -> str:
    """Ověření, že otevřená zpráva obsahuje pouze znaky z platné abecedy."""
    text_lower = text.lower()
    invalid = [ch for ch in text_lower if ch not in abeceda]
    if invalid:
        raise ValueError(
            f"Text obsahuje nepodporované znaky: {sorted(set(invalid))}. Použijte pouze znaky {abeceda}."
        )
    return text_lower


def build_mappings(abeceda: list[str], start_index: int) -> dict:
    """
    Vytvoření mapování mezi znaky abecedy a jejich číselnými pozicemi.
    """
    str2int = {v: k for k, v in enumerate(abeceda, start=start_index)}
    int2str = dict(enumerate(abeceda, start=start_index))
    return {
        "str2int": str2int,
        "int2str": int2str,
    }


def clean_text(text: str, abeceda: list[str]) -> str:
    """Ověření, že otevřená zpráva obsahuje pouze znaky z platné abecedy."""
    text_lower = text.lower()
    text_clean = [ch for ch in text_lower if ch in abeceda]
    return ''.join(text_clean)
    