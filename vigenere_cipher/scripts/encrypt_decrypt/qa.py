from vigenere_cipher.utils.input import ask_yes_no
from vigenere_cipher.scripts.encrypt_decrypt.encrypt import run_sifrovani
from vigenere_cipher.scripts.encrypt_decrypt.decrypt import run_desifrovani


def ziskej_sifrovany_text() -> str:
    print("\n📝 Chceš zašifrovat nějaký svůj text nebo načíst ze souboru?")
    print("Y = načíst z .txt souboru, N = zadat ručně.")
    volba = ask_yes_no("Zvol")
    if volba:
        nazev = input("Zadej název souboru (např. tajna_zprava.txt): ").strip()
        try:
            with open(nazev, "r", encoding='utf-8') as f:
                sifrovany_text = f.read()
            print(f"✅ Text načten ze souboru '{nazev}' ({len(sifrovany_text)} znaků)")
        except Exception as e:
            print(f"❌ Chyba při čtení souboru: {e}")
    else:
        sifrovany_text = input("Zadej text k zašifrování: ").strip()
    return sifrovany_text
    

def ziskej_tajny_klic() -> str:
    tajny_klic = input("Zadej tajný klíč pro šifrování: ").strip()
    return tajny_klic
    

def proved_sifrovani(text: str, klic: str, ) -> str:
    sifrovana_zprava = run_sifrovani(text, klic)["text"]
    return sifrovana_zprava


def uloz_sifrovany_text(sifrovany_text: str) -> None:
    print("\n📝 Chceš zašifrovaný text uložit do souboru?")
    volba = ask_yes_no("Zvol")
    if volba:
        nazev = input("Zadej název souboru pro uložení (např. sifrovana_zprava.txt): ").strip()
        try:
            with open(nazev, "w", encoding='utf-8') as f:
                f.write(sifrovany_text)
            print(f"✅ Text úspěšně uložen do souboru '{nazev}'")
        except Exception as e:
            print(f"❌ Chyba při zápisu do souboru: {e}")


def zisket_text_pro_desifrovani() -> str:
    print("\n📝 Chceš dešifrovat nějaký svůj text nebo načíst ze souboru?")
    print("Y = načíst z .txt souboru, N = zadat ručně")
    volba = ask_yes_no("Zvol")
    if volba:
        nazev = input("Zadej název souboru (např. sifrovana_zprava.txt): ").strip()
        try:
            with open(nazev, "r", encoding='utf-8') as f:
                desifrovany_text = f.read()
            print(f"✅ Text načten ze souboru '{nazev}' ({len(desifrovany_text)} znaků)")
            return desifrovany_text
        except Exception as e:
            print(f"❌ Chyba při čtení souboru: {e}")
    else:
        desifrovany_text = input("Zadej text k dešifrování: ").strip()

        return desifrovany_text
    

def proved_desifrovani(text: str, klic: str, ) -> str:
    desifrovana_zprava = run_desifrovani(text, klic)["text"]
    return desifrovana_zprava


def uloz_desifrovany_text(desifrovany_text: str) -> None:
    print("\n📝 Chceš zašifrovaný text uložit do souboru?")
    volba = ask_yes_no("Zvol")
    if volba:
        nazev = input("Zadej název souboru pro uložení (např. desifrovana_zprava.txt): ").strip()
        try:
            with open(nazev, "w", encoding='utf-8') as f:
                f.write(desifrovany_text)
            print(f"✅ Text úspěšně uložen do souboru '{nazev}'")
        except Exception as e:
            print(f"❌ Chyba při zápisu do souboru: {e}")