#!/usr/bin/env python3
"""
Vigenère Cipher - Hlavní vstupní bod
Interaktivní program pro šifrování, dešifrování a lámání Vigenèrovy šifry.
"""

import sys


def print_header():
    """Vytiskne hlavičku programu."""
    print("\n" + "═" * 61)
    print("║" + " " * 59 + "║")
    print("║" + "  🔐 Vigenère Cipher - Šifrovací nástroj  ".center(59) + "║")
    print("║" + " " * 59 + "║")
    print("═" * 61)


def print_menu():
    """Vytiskne hlavní menu."""
    print("\n" + "─" * 61)
    print("Vyber operaci:")
    print("  1) 🔒 Šifrování / Dešifrování (se znalostí klíče)")
    print("  2) 🔓 Lámání šifry (Kasiski + frekvenční analýza)")
    print("  3) ❌ Ukončit program")
    print("─" * 61)


def run_encrypt_decrypt():
    """Spustí modul pro šifrování/dešifrování."""
    try:
        from vigenere_cipher.scripts.encrypt_decrypt.run_encrypt_decrypt import run_once
        print("\n" + "═" * 61)
        print("║  Modul: Šifrování / Dešifrování".ljust(60) + "║")
        print("═" * 61)
        run_once()
    except ImportError as e:
        print(f"\n❌ Chyba při importu modulu: {e}")
        print("Ujisti se, že jsi spustil 'pip install -e .' z kořenového adresáře.")
        return False
    except Exception as e:
        print(f"\n❌ Nastala chyba: {e}")
        return False
    return True


def run_break_cipher():
    """Spustí modul pro lámání šifry."""
    try:
        from vigenere_cipher.scripts.break_cipher.run_break_cipher import main as break_main
        print("\n" + "═" * 61)
        print("║  Modul: Lámání šifry (Kasiski analýza)".ljust(60) + "║")
        print("═" * 61)
        break_main()
    except ImportError as e:
        print(f"\n❌ Chyba při importu modulu: {e}")
        print("Ujisti se, že jsi spustil 'pip install -e .' z kořenového adresáře.")
        return False
    except KeyboardInterrupt:
        print("\n\n⚠️  Operace přerušena uživatelem.")
        return True
    except Exception as e:
        print(f"\n❌ Nastala chyba: {e}")
        return False
    return True


def main():
    """Hlavní funkce programu."""
    print_header()
    
    while True:
        print_menu()
        
        try:
            volba = input("\nZvol možnost (1-3): ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\n👋 Program ukončen.")
            sys.exit(0)
        
        if volba == "1":
            run_encrypt_decrypt()
            
        elif volba == "2":
            run_break_cipher()
            
        elif volba == "3":
            print("\n✅ Děkuji za použití Vigenère Cipher!")
            print("👋 Nashledanou!\n")
            sys.exit(0)
            
        else:
            print("\n⚠️  Neplatná volba! Zadej číslo 1, 2 nebo 3.")
            continue
        
        # Po dokončení operace se zeptat, jestli pokračovat
        try:
            pokracovat = input("\n🔄 Chceš provést další operaci? (Y/N): ").strip().lower()
            if pokracovat not in ['y', 'yes', 'ano', 'a']:
                print("\n✅ Děkuji za použití Vigenère Cipher!")
                print("👋 Nashledanou!\n")
                sys.exit(0)
        except (KeyboardInterrupt, EOFError):
            print("\n\n👋 Program ukončen.")
            sys.exit(0)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Program přerušen uživatelem.")
        print("👋 Nashledanou!\n")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Kritická chyba: {e}")
        sys.exit(1)
