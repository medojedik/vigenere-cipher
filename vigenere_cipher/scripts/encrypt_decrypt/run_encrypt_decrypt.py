from vigenere_cipher.scripts.encrypt_decrypt.qa import (
    ziskej_sifrovany_text,
    ziskej_tajny_klic,
    proved_sifrovani,
    uloz_sifrovany_text,
    zisket_text_pro_desifrovani,
    proved_desifrovani,
    uloz_desifrovany_text
)
from vigenere_cipher.utils.input import ask_yes_no


def run_once() -> None:
    volba_sifrovani = ask_yes_no("Chceš zašifrovat nějaký text?")
    if volba_sifrovani:
        sifrovany_text = ziskej_sifrovany_text()
        tajny_klic = ziskej_tajny_klic()
        sifrovana_zprava = proved_sifrovani(sifrovany_text, tajny_klic)
        print(f"\n🔐 Zašifrovaná zpráva:\n{sifrovana_zprava}")
        uloz_sifrovany_text(sifrovana_zprava)
    else:
        print("\n🔓 Přecházím k dešifrování textu.")

    volba_desifrovani = ask_yes_no("Chceš dešifrovat nějaký text?")
    if volba_desifrovani:
        desifrovany_text = zisket_text_pro_desifrovani()
        print(f"\n🔓 Dešifrovaná zpráva:\n{desifrovany_text}")
        tajny_klic_desifrovani = ziskej_tajny_klic()
        desifrovana_zprava = proved_desifrovani(desifrovany_text, tajny_klic_desifrovani)
        print(f"\n🔐 Zašifrovaná zpráva po dešifrování:\n{desifrovana_zprava}")
        uloz_desifrovany_text(desifrovana_zprava)
    else:
        volba_end = ask_yes_no("Chceš ukončit program?")
        if volba_end:
            print("\n✅ Konec programu. Děkuji za použití šifry Vigenère!")
        else:
            print("\n🔄 Restart.")


if __name__ == "__main__":
    while True:
        run_once()
        if not ask_yes_no("Chceš spustit znovu?"):
            print("\n👋 Ukončeno.")
            break

