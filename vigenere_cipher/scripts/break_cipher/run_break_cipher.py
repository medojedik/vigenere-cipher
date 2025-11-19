from vigenere_cipher.utils.input import ask_yes_no
from vigenere_cipher.constants.abeceda import ABECEDA_MAPPING
from vigenere_cipher.main.analyse_encrypted_text import analyze_text
from vigenere_cipher.main.frequency_analyses import derive_key_interactively, derive_key_automatic, decrypt_with_key

def main():
    print("=" * 60)
    print("🔐 Frekvenční analýza pro lámání Vigenèrovy šifry")
    print("=" * 60)
    
    # Volba abecedy
    abeceda_typ = input("Jakou abecedy chceš použít? (1 - EN bez mezery, 2 - EN s mezerou): ")
    try:
        abeceda = ABECEDA_MAPPING[abeceda_typ]
    except KeyError:
        raise ValueError("Nevybraná platná abeceda. Zadej 1 (abeceda bez mezery) nebo 2 (abeceda s mezerou).")
    print(f"✅ Zvolena abeceda: {'a-z + mezera' if abeceda_typ == '2' else 'a-z'}")
    
    # Zadání textu nebo načtení ze souboru
    print("\n📝 Chceš zadat šifrovaný text ručně, nebo načíst ze souboru?")
    print("Y = načíst z .txt souboru, N = zadat ručně")
    volba = input("Zvol Y/N: ").strip().lower()
    if volba == 'y':
        nazev = input("Zadej název souboru (např. tajna_zprava.txt): ").strip()
        try:
            with open(nazev, 'r', encoding='utf-8') as f:
                sifrovany_text = f.read()
            print(f"✅ Text načten ze souboru '{nazev}' ({len(sifrovany_text)} znaků)")
        except Exception as e:
            print(f"❌ Chyba při čtení souboru: {e}")
            return
    else:
        print("\n📝 Zadej šifrovaný text (víceřádkový - ukonči prázdným řádkem):")
        lines = []
        while True:
            line = input()
            if not line:
                break
            lines.append(line)
        sifrovany_text = '\n'.join(lines)
    
    if not sifrovany_text.strip():
        print("⚠️  Žádný text nebyl zadán!")
        return
    
    # Spustit analýzu
    vysledky = analyze_text(sifrovany_text, abeceda)
    
    # Uložit výsledky?
    if ask_yes_no("\n💾 Chceš uložit výsledky do souboru?"):
        filename = input("📂 Zadej název souboru (např. vysledky.txt): ").strip()
        if not filename:
            filename = "frequency_analysis_results.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write("Výsledky frekvenční analýzy\n")
            f.write("=" * 60 + "\n\n")
            f.write(f"Délka vyčištěného textu: {len(vysledky['cista_zprava'])} znaků\n")
            f.write(f"Velikost n-gramu: {vysledky['ngram_size']}\n")
            f.write(f"Počet opakujících se n-gramů: {len(vysledky['repeating_ngrams'])}\n")
            f.write(f"Vybraná délka klíče: {vysledky['key_length']}\n\n")
            f.write("TOP kandidáti na délku klíče:\n")
            for delitel, count in vysledky['top_delitele']:
                f.write(f"  {delitel}: {count}x\n")
            f.write(f"\nPočet skupin: {len(vysledky['skupiny'])}\n")
            for idx, skupina in enumerate(vysledky['skupiny']):
                f.write(f"  Skupina {idx+1}: {len(skupina)} znaků\n")
        
        print(f"✅ Výsledky uloženy do '{filename}'")
    

    # Výběr režimu odhadu klíče
    while True:
        freq_lang = input("\n Jaký jazyk (pro frekvenční analýzu) má šifrovaný text? Zadej 1 pro angličtinu nebo 2 pro češtinu (bez diakritiky): ").strip()
        if freq_lang in ['1', '2']:
            break
        else:
            print("⚠️  Zadej 1 nebo 2.")
    
    print("\n🔍 Jak chceš odhadnout písmena klíče?")
    print("1) Interaktivně (ručně potvrzovat každé písmeno)")
    print("2) Automaticky (vybrat písmeno s nejmenší odchylkou)")
    while True:
        mode = input("Zadej 1 nebo 2: ").strip()
        if mode == '1':
            tajny_klic = derive_key_interactively(vysledky, freq_lang)
            break
        elif mode == '2':
            tajny_klic = derive_key_automatic(vysledky, freq_lang)
            break
        else:
            print("⚠️  Zadej 1 nebo 2!")

    if '?' not in tajny_klic:
        decrypted = decrypt_with_key(vysledky, tajny_klic)
        print("\n📜 Dešifrovaný text:")
        print(decrypted)
    else:
        print("\n⚠️  Klíč obsahuje neznámé písmeno '?', dešifrování může být nepřesné.")
        decrypted = decrypt_with_key(vysledky, tajny_klic)
        print(decrypted)

    # Uložit výsledky?
    if ask_yes_no("\n💾 Chceš uložit výsledky do souboru?"):
        filename = input("📂 Zadej název souboru (např. desifrovana_zprava.txt): ").strip()
        if not filename:
            filename = "decrypted_cipher_results.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(decrypted)
        print(f"✅ Výsledky uloženy do '{filename}'")
        
    print("\n" + "=" * 60)
    print("✅ Analýza dokončena!")
    print("💡 Můžeš znovu spustit skript s jinými parametry nebo klíč dále zpřesnit.")
    print("=" * 60)


if __name__ == "__main__":
    main()