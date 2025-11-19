from vigenere_cipher.utils.encrypt_decrypt import clean_text, build_mappings
from vigenere_cipher.constants.abeceda import EN_ABECEDA

def sifrovani(otevrena_zprava: str, tajny_klic: str, abeceda: list[str] = EN_ABECEDA) -> str:
    """Vigenèrova šifra - šifrování otevřené zprávy pomocí tajného klíče a zadané abecedy."""

    if not tajny_klic:
        raise ValueError("Tajný klíč nesmí být prázdný.")
    if not otevrena_zprava:
        raise ValueError("Otevřená zpráva nesmí být prázdná.")

    otevrena_zprava = clean_text(otevrena_zprava, abeceda)
    tajny_klic = clean_text(tajny_klic, abeceda)

    MOD = len(abeceda)
    
    # Pozor: rozdíl v mapování pro text (1-indexované znamená pozici v abecedě) a klíč (0-indexované znamená posun)
    text_map = build_mappings(abeceda, start_index=1)
    klic_map = build_mappings(abeceda, start_index=0)

    tajny_klic_int = [klic_map["str2int"][ch] for ch in tajny_klic]
    otevrena_zprava_int = [text_map["str2int"][ch] for ch in otevrena_zprava]

    sifrovana_zprava = []
    delka_klice = len(tajny_klic)
    
    for index, otevrene_pismo_int in enumerate(otevrena_zprava_int):
        
        # ci = (pi + ki)(mod "delka abecedy")
        absolutni_hodnota = (otevrene_pismo_int + tajny_klic_int[index % delka_klice])
        finalni_hodnota_pismene = absolutni_hodnota % MOD

        if finalni_hodnota_pismene == 0:
            finalni_hodnota_pismene = MOD

        sifrovana_zprava.append(text_map["int2str"][finalni_hodnota_pismene])
    return "".join(sifrovana_zprava)