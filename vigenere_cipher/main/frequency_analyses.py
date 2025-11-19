from vigenere_cipher.utils.frequency_analyses import attempt_decrypt_group, frequency_profile, comparison_table, print_two_histograms
from vigenere_cipher.constants.distribuce_abecedy import FREKVENCE_MAPPING
from vigenere_cipher.utils.input import ask_yes_no
from vigenere_cipher.main.decrypt import desifrovani


def derive_key_interactively(vysledky: dict, freq_lang: str) -> str:
    """
    Pro každou skupinu (odpovídající jedné Caesarově šifře) zkouší postupně
    všechna písmena abecedy jako potenciální klíčové písmeno. U každého pokusu
    zobrazí tabulku frekvencí dešifrovaného textu vs. očekávané anglické frekvence.
    Uživatel potvrdí zda distribuce odpovídá; pokud ne, pokračuje na další písmeno.
    Vrací odhadnutý tajný klíč.
    - vysledky: výstup z analyze_text(), obsahuje skupiny a abecedu
    """
    abeceda = vysledky['abeceda']
    skupiny = vysledky['skupiny']
    odhad_klice = []

    distribuce_jazyka = FREKVENCE_MAPPING.get(freq_lang)
    if distribuce_jazyka is None:
        raise ValueError(f"Nenalezena distribuce pro jazyk: {freq_lang}")

    print("\n🔑 Spouštím interaktivní odhad písmen klíče pomocí frekvenční analýzy.")
    print("Pro každou skupinu budu zkoušet písmena 'a'.. až dokud nepotvrdíš shodu.")

    for idx, group in enumerate(skupiny):
        print(f"\n=== Skupina {idx+1}/{len(skupiny)} - délka {len(group)} znaků ===")
        while True:  # umožní opakované procházení celé abecedy
            found = False
            for letter in abeceda:
                decrypted = attempt_decrypt_group(group, letter, abeceda)
                profile = frequency_profile(decrypted, abeceda)
                table = comparison_table(profile, distribuce_jazyka, abeceda)
                avg_diff = table['abs_odchylka'].mean()
                print(f"\nPokus s písmenem klíče: '{letter}' (průměrná absolutní odchylka {avg_diff:.2f})")
                # Histogramy pro rychlou vizuální kontrolu
                print_two_histograms(profile, distribuce_jazyka, abeceda)
                if ask_yes_no("Odpovídá tato distribuce angličtině?"):
                    odhad_klice.append(letter)
                    print(f"✅ Přidáno písmeno '{letter}' do klíče.")
                    found = True
                    break
            if found:
                break  # jdeme na další skupinu
            # žádné písmeno nepotvrzeno – nabídka opakování nebo ruční volby
            print("⚠️  Žádné písmeno nebylo potvrzeno.")
            if ask_yes_no("Chceš zkusit znovu celou abecedu pro tuto skupinu?"):
                continue  # zopakuj cyklus while True
            # Ruční výběr nebo '?' pokud nechce zadávat
            manual = input("Zadej ručně písmeno klíče pro tuto skupinu (ENTER = '?'): ").strip().lower()
            if manual and manual in abeceda:
                odhad_klice.append(manual)
                print(f"✅ Ručně přidáno písmeno '{manual}' do klíče.")
            else:
                odhad_klice.append('?')
                print("❓ Přidáno '?' – písmeno neznámé.")
            break  # dokončeno pro tuto skupinu

    tajny_klic = ''.join(odhad_klice)
    print(f"\n🔐 Odhadnutý tajný klíč: {tajny_klic}")
    return tajny_klic


def derive_key_automatic(vysledky: dict, freq_lang: str) -> str:
    """
    Pro každou skupinu automaticky vybere písmeno s nejmenší průměrnou absolutní odchylkou
    od anglické frekvence. Vrací odhadnutý tajný klíč.
    - vysledky: výstup z analyze_text(), obsahuje skupiny a abecedu
    """
    abeceda = vysledky['abeceda']
    skupiny = vysledky['skupiny']
    odhad_klice = []

    distribuce_jazyka = FREKVENCE_MAPPING.get(freq_lang)
    if distribuce_jazyka is None:
        raise ValueError(f"Nenalezena distribuce pro jazyk: {freq_lang}")

    print("\n🤖 Automatický odhad písmen klíče pomocí frekvenční analýzy...")
    for idx, group in enumerate(skupiny):
        best_letter = None
        best_diff = float('inf')
        for letter in abeceda:
            decrypted = attempt_decrypt_group(group, letter, abeceda)
            profile = frequency_profile(decrypted, abeceda)
            table = comparison_table(profile, distribuce_jazyka, abeceda)
            avg_diff = table['abs_odchylka'].mean()
            if avg_diff < best_diff:
                best_diff = avg_diff
                best_letter = letter
        odhad_klice.append(best_letter)
        print(f"Skupina {idx+1}: nejlepší písmeno '{best_letter}' (průměrná odchylka {best_diff:.2f})")
        # Vytisknout histogramy pro nejlepší písmeno
        decrypted_best = attempt_decrypt_group(group, best_letter, abeceda)
        profile_best = frequency_profile(decrypted_best, abeceda)
        print_two_histograms(profile_best, distribuce_jazyka, abeceda)
    tajny_klic = ''.join(odhad_klice)
    print(f"\n🔐 Automaticky odhadnutý tajný klíč: {tajny_klic}")
    return tajny_klic


def decrypt_with_key(vysledky: dict, tajny_klic: str) -> str:
    """
    Dešifruje celý původní vyčištěný text pomocí odhadnutého klíče.
    - vysledky: výstup z analyze_text(), obsahuje vyčištěný text a abecedu
    - tajny_klic: odhadnutý tajný klíč
    Vrací dešifrovaný text.
    """
    text = vysledky['cista_zprava']
    abeceda = vysledky['abeceda']
    decrypted = desifrovani(text, tajny_klic, abeceda)
    return decrypted
