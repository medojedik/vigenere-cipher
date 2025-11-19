from collections import Counter


def delitele(n: int) -> set[int]:
    """Vrátí všechny dělitele čísla n."""
    result = set()
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            result.add(i)
            result.add(n // i)
    return result


def find_repeating_ngrams(text: str, ngram_size: int) -> dict[str, int]:
    """Najde opakující se n-gramy v textu."""
    ngrams = [text[i:i+ngram_size] for i in range(len(text) - ngram_size + 1)]
    pocet = Counter(ngrams)
    return {gram: count for gram, count in pocet.items() if count > 1}


def calculate_distances(text: str, repeating_ngrams: dict[str, int], ngram_size: int) -> dict[str, list[int]]:
    """Vypočítá vzdálenosti mezi opakujícími se n-gramy."""
    vzdalenosti = {}
    for gram in repeating_ngrams.keys():
        pozice = [i for i in range(len(text) - ngram_size + 1) if text[i:i+ngram_size] == gram]
        vzdalenosti[gram] = [pozice[i+1] - pozice[i] for i in range(len(pozice)-1)]
    return vzdalenosti  


def find_divisors_for_distances(vzdalenosti: dict[str, list[int]]) -> tuple[dict[str, set[int]], list[int]]:
    """Najde dělitele pro vzdálenosti všech n-gramů."""
    delitele_vzdalenosti = {}
    delitele_all = []
    
    for gram, vzd_list in vzdalenosti.items():
        if vzd_list:  # pokud existuje alespoň jedna vzdálenost
            dels = delitele(vzd_list[0])
            delitele_vzdalenosti[gram] = dels
            delitele_all.extend(list(dels))
    
    return delitele_vzdalenosti, delitele_all