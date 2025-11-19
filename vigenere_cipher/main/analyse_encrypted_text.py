from vigenere_cipher.utils.encrypt_decrypt import clean_text
from vigenere_cipher.utils.breaking import calculate_distances, find_repeating_ngrams, find_divisors_for_distances
from vigenere_cipher.constants.abeceda import EN_ABECEDA
from collections import Counter
import pandas as pd

ERROR_MESSAGE_PLATNE_CISLO = "⚠️  Zadej platné číslo!"
COUNT_APPEARANCES = "Počet výskytů"


def analyze_text(sifrovany_text: str, abeceda: list[str] = EN_ABECEDA) -> dict:
    """
    Hlavní funkce pro analýzu šifrovaného textu.
    Vrací slovník s výsledky analýzy.
    """
    
    # Validace textu a prevedeni pismen na male
    cista_zprava = clean_text(sifrovany_text, abeceda)
    print(f"\n📝 Vyčištěný text má {len(cista_zprava)} znaků.")
    
    # Zeptat se na velikost n-gramu
    while True:
        try:
            ngram_size = int(input("\n🔢 Zadej velikost n-gramu (doporučeno 3-4): "))
            if ngram_size < 2:
                print("⚠️  N-gram musí být alespoň 2")
                continue
            break
        except ValueError:
            print(ERROR_MESSAGE_PLATNE_CISLO)
    
    # Najít opakující se n-gramy
    print(f"\n🔍 Hledám opakující se {ngram_size}-gramy...")
    repeating = find_repeating_ngrams(cista_zprava, ngram_size)
    print(f"✅ Nalezeno {len(repeating)} opakujících se {ngram_size}-gramů")
    
    # Zeptat se kolik zobrazit
    while True:
        try:
            top_n = int(input(f"\n📊 Kolik TOP n-gramů chceš vidět? (max {len(repeating)}): "))
            if 0 < top_n <= len(repeating):
                break
            print(f"⚠️  Zadej číslo mezi 1 a {len(repeating)}")
        except ValueError:
            print(ERROR_MESSAGE_PLATNE_CISLO)
    
    # Zobrazit TOP n-gramy
    df_ngrams = pd.DataFrame(repeating.items(), columns=[f'{ngram_size}-gram', COUNT_APPEARANCES])
    df_ngrams = df_ngrams.sort_values(COUNT_APPEARANCES, ascending=False)
    print(f"\n📋 TOP {top_n} opakujících se {ngram_size}-gramů:")
    print(df_ngrams.head(top_n).to_string(index=False))
    
    # Vypočítat vzdálenosti
    print("\n📏 Počítám vzdálenosti mezi opakujícími se n-gramy...")
    vzdalenosti = calculate_distances(cista_zprava, repeating, ngram_size)
    
    # Najít dělitele
    print("\n🔢 Hledám dělitele vzdáleností...")
    delitele_vzd, delitele_all = find_divisors_for_distances(vzdalenosti)
    
    # Tabulka: ngram | vzdalenost | delitele
    rows = []
    for gram, vzd_list in vzdalenosti.items():
        dels = delitele_vzd.get(gram, set())
        rows.append({
            'ngram': gram,
            'vzdalenost': vzd_list,
            'delitele': sorted(dels)
        })
    
    df_analysis = pd.DataFrame(rows, columns=['ngram', 'vzdalenost', 'delitele'])
    print(f"\n📋 Analýza vzdáleností a dělitelů (prvních {min(10, len(df_analysis))} řádků):")
    print(df_analysis.head(10).to_string(index=False))
    
    # TOP kandidáti na délku klíče
    delitele_counter = Counter(delitele_all)
    top_delitele = delitele_counter.most_common(10)
    
    print("\n🎯 TOP kandidáti na délku klíče (nejčastější dělitelé):")
    df_candidates = pd.DataFrame(top_delitele, columns=['Délka klíče', 'Počet výskytů'])
    print(df_candidates.to_string(index=False))
    
    # Uživatel vybere délku klíče
    while True:
        try:
            print("💡 Hint: Zpravidla je nejlepší vzít největší hodnotu z nejčastěji vyskytovaných dělitelů.")
            key_length = int(input(f"\n🔑 Vyber pravděpodobnou délku klíče (doporučeno: {top_delitele[0][0]} nebo větší): "))
            if key_length < 1:
                print("⚠️  Délka klíče musí být alespoň 1")
                continue
            break
        except ValueError:
            print(ERROR_MESSAGE_PLATNE_CISLO)
    
    # Rozdělit na skupiny podle délky klíče
    print(f"\n✂️  Rozděluji text na {key_length} skupin (každá = jedna Caesarova šifra)...")
    skupiny = ['' for _ in range(key_length)]
    for i, char in enumerate(cista_zprava):
        skupiny[i % key_length] += char
    
    print(f"✅ Vytvořeno {key_length} skupin:")
    for idx, skupina in enumerate(skupiny):
        print(f"   Skupina {idx+1}: {len(skupina)} znaků")
    
    return {
        'cista_zprava': cista_zprava,
        'ngram_size': ngram_size,
        'repeating_ngrams': repeating,
        'vzdalenosti': vzdalenosti,
        'delitele_vzdalenosti': delitele_vzd,
        'top_delitele': top_delitele,
        'key_length': key_length,
        'skupiny': skupiny,
        'abeceda': abeceda
    }