from vigenere_cipher.main.encrypt import sifrovani
from vigenere_cipher.utils.input import ask_yes_no
from vigenere_cipher.constants.abeceda import ABECEDA_MAPPING


def run_sifrovani(text: str = None, klic: str = None, abeceda_typ: str = None) -> dict:
    if not text:
        text = input("Napiš otevřenou zprávu (bez diakritiky): ")
    if not klic:
        klic = input("Napiš tajný klíč (bez diakritiky): ")
    if not abeceda_typ:
        abeceda_typ = input("Jakou abecedy chceš použít? (1 - EN bez mezery, 2 - EN s mezerou): ")

    try:
        abeceda = ABECEDA_MAPPING[abeceda_typ]
    except KeyError:
        raise ValueError("Nevybraná platná abeceda. Zadej 1 (abeceda bez mezery) nebo 2 (abeceda s mezerou).")
    
    try:
        zasifrovana_zprava = sifrovani(otevrena_zprava=text, tajny_klic=klic, abeceda=abeceda)
        print("Zašifrovaná zpráva:")
        print(zasifrovana_zprava)
        return {
            "text": zasifrovana_zprava,
            "klic": klic,
            "abeceda": abeceda,
        }
    except Exception as e:
        print(f"Chyba: {e}")
