def ask_yes_no(prompt: str) -> bool:
    while True:
        ans = input(f"{prompt} (Y/N): ").strip().lower()
        if ans in ("y", "yes", "ano", "a"):
            return True
        if ans in ("n", "no", "ne"):
            return False
        print("Prosím odpověz Y nebo N.")


def clean_text(text: str, abeceda: list[str]) -> str:
    """Vyčistí text od nežádoucích znaků."""
    return ''.join([char for char in text.lower() if char in abeceda])