from collections import Counter
import pandas as pd
from vigenere_cipher.main.decrypt import desifrovani

def frequency_profile(text: str, abeceda: list[str]) -> dict[str, float]:
    """Vrátí procentuální výskyt každého znaku abecedy v textu."""
    total = len(text) or 1
    counts = Counter(text)
    return {ch: (counts.get(ch, 0) / total) * 100 for ch in abeceda}


def comparison_table(observed: dict[str, float], english_freq: dict[str, float], abeceda: list[str]) -> pd.DataFrame:
    """Postaví tabulku s očekávanou vs. pozorovanou frekvencí a rozdílem."""
    rows = []
    for ch in abeceda:
        exp = english_freq.get(ch.upper(), 0.0)  # anglické frekvence jsou v UPPER
        obs = observed.get(ch, 0.0)
        diff = abs(exp - obs)
        rows.append({'pismeno': ch, 'ocekavana_%': round(exp, 2), 'pozorovana_%': round(obs, 2), 'abs_odchylka': round(diff, 2)})
    df = pd.DataFrame(rows)
    return df.sort_values('pismeno')


def visible_symbol(ch: str) -> str:
    """Vrátí viditelný symbol pro tisk (např. náhrada mezery)."""
    if ch == ' ':
        return '[mezera]'
    return ch


def print_two_histograms(observed: dict[str, float], english_freq: dict[str, float], abeceda: list[str], width: int = 30) -> None:
    """Vytiskne dva histogramy (pozorovaná vs. očekávaná) vedle sebe v %.
    - observed: frekvenční profil v % pro aktuální text
    - english_freq: očekávané anglické frekvence v % (A..Z)
    - abeceda: pořadí znaků pro tisk
    - width: šířka pruhů
    """
    # Porovnávej jen znaky s očekávanou distribucí (typicky a-z), mezery vynecháme
    chars = [ch for ch in abeceda if ch != ' ']

    # Renormalizace pozorované distribuce pouze na vybrané znaky (aby součet byl 100 %)
    sum_obs = sum(observed.get(ch, 0.0) for ch in chars) or 1e-6
    observed_norm = {ch: (observed.get(ch, 0.0) / sum_obs) * 100.0 for ch in chars}

    # Renormalizace očekávané distribuce na stejné znaky a měřítko 0..100 %
    exp_raw = {ch: english_freq.get(ch.upper(), 0.0) for ch in chars}
    sum_exp = sum(exp_raw.values()) or 1e-6
    expected_norm = {ch: (exp_raw[ch] / sum_exp) * 100.0 for ch in chars}

    # Sdílené měřítko přes obě (už normalizované) distribuce
    max_obs = max(observed_norm.values(), default=0.0)
    max_exp = max(expected_norm.values(), default=0.0)
    scale_max = max(max_obs, max_exp, 1e-6)

    print("\n📈 Odhadovaná vs. skutečná distribuce (%)")
    print(" znak     | odhadovaná".ljust(19 + width) + " | skutečná")
    for ch in chars:
        obs = observed_norm.get(ch, 0.0)
        exp = expected_norm.get(ch, 0.0)
        obs_bar_len = int(round((obs / scale_max) * width))
        exp_bar_len = int(round((exp / scale_max) * width))
        obs_bar = '█' * obs_bar_len
        exp_bar = '░' * exp_bar_len
        label = visible_symbol(ch)
        left = f" {label:>8} | {obs_bar:<{width}} {obs:6.2f}%"
        right = f" {exp_bar:<{width}} {exp:6.2f}%"
        print(left + " |" + right)


def attempt_decrypt_group(group: str, letter: str, abeceda: list[str]) -> str:
    """Dešifruje skupinu pomocí opakovaného klíče tvořeného daným písmenem."""
    key = letter * len(group)
    return desifrovani(sifrovana_zprava=group, tajny_klic=key, abeceda=abeceda)