# Vigenère Cipher - Šifrovací nástroj

Kompletní implementace Vigenèrovy šifry s podporou šifrování, dešifrování a automatického lámání šifer pomocí Kasiski analýzy a frekvenční analýzy.

## 📋 Funkce

- **Šifrování textu** pomocí Vigenèrovy šifry s tajným klíčem
- **Dešifrování textu** se znalostí tajného klíče
- **Automatické lámání šifry** pomocí:
  - Kasiski analýzy (detekce opakujících se n-gramů)
  - Frekvenční analýzy (srovnání s anglickou distribucí písmen)
  - Interaktivní i automatické odvození klíče
- **Podpora dvou abeced**:
  - `a-z` (26 znaků)
  - `a-z + mezera` (27 znaků)
- **Import/export** textu ze souborů

## 🔧 Instalace

### 1. Klonování projektu
```bash
git clone https://github.com/medojedik/vigenere-cipher.git
```

### 2. Vytvoření virtuálního prostředí
```bash
python3 -m venv .venv
```

### 3. Aktivace virtuálního prostředí

**macOS/Linux:**
```bash
source .venv/bin/activate
```

**Windows:**
```bash
.venv\Scripts\activate
```

### 4. Instalace balíčku
```bash
pip install -e .
```

## 🚀 Použití

### Spuštění hlavního programu

Z kořenového adresáře projektu spusť:

```bash
python main.py
```

Program nabídne interaktivní menu s možnostmi:

```
╔═══════════════════════════════════════════════════════════╗
║         🔐 Vigenère Cipher - Hlavní menu                ║
╚═══════════════════════════════════════════════════════════╝

Vyber operaci:
  1) 🔒 Šifrování / Dešifrování (se znalostí klíče)
  2) 🔓 Lamání šifry (Kasiski + frekvenční analýza)
  3) ❌ Ukončit program
```

### 1. Šifrování / Dešifrování

Tento modul umožňuje **šifrovat** otevřený text pomocí tajného klíče nebo **dešifrovat** šifrovaný text se znalostí klíče.

#### Princip Vigenèrovy šifry

Vigenèrova šifra je polyalfabetická substituční šifra, která používá tajný klíč k posunům písmen:

**Šifrování:**
- Každé písmeno otevřeného textu se posune podle odpovídajícího písmene klíče
- Klíč se opakuje, pokud je kratší než text
- Vzorec: `ci = (pi + ki) mod N`, kde N je velikost abecedy

**Dešifrování:**
- Provádí se reverzní operace
- Vzorec: `pi = (ci - ki) mod N`

#### Průběh práce s modulem

1. **Volba operace:**
   - Program se zeptá, zda chceš šifrovat nebo dešifrovat text

2. **Zadání textu:**
   - **Ruční zadání:** Napiš text přímo do konzole
   - **Ze souboru:** Načti obsah z `.txt` souboru (např. `tajna_zprava.txt`)

3. **Zadání klíče:**
   - Zadej tajný klíč (slovo nebo frázi bez diakritiky)
   - Klíč může být libovolně dlouhý

4. **Volba abecedy:**
   - **Typ 1:** Pouze písmena `a-z` (26 znaků)
   - **Typ 2:** Písmena `a-z` + mezera (27 znaků)

5. **Uložení výsledku:**
   - Program nabídne možnost uložit výsledek do souboru

#### Praktický příklad - Šifrování

```
🔒 Chceš zašifrovat nějaký text? (Y/N): Y

📝 Zadej text k zašifrování: ATTACKATDAWN
🔑 Zadej tajný klíč: LEMON
📚 Jakou abecedu použít? (1 - a-z, 2 - a-z + mezera): 1

🔐 Zašifrovaná zpráva:
LXFOPVEFRNHR

💾 Chceš uložit výsledek? (Y/N): Y
📁 Název souboru: sifrovana_zprava.txt
✅ Text úspěšně uložen!
```

#### Praktický příklad - Dešifrování

```
🔒 Chceš zašifrovat nějaký text? (Y/N): N
🔓 Přecházím k dešifrování textu.

🔓 Chceš dešifrovat nějaký text? (Y/N): Y

📝 Načíst ze souboru? (Y/N): Y
📁 Název souboru: sifrovana_zprava.txt
✅ Text načten (12 znaků)

🔑 Zadej tajný klíč: LEMON
📚 Jakou abecedu použít? (1 - a-z, 2 - a-z + mezera): 1

🔓 Dešifrovaná zpráva:
ATTACKATDAWN
```

#### Důležité poznámky

- Text i klíč se automaticky převedou na malá písmena
- Znaky mimo zvolenou abecedu jsou odstraněny
- Pro text s mezerami použij abecedu typu 2
- Stejný klíč musí být použit pro šifrování i dešifrování

### 2. Lámání šifry
**Aktuální soubory pro testování**: V repozitáři jsou aktuálně dva soubory, které jsou zašifrované a nikdo nezná tajný klíč. Zkus šifru prolomit pomocí Kasiského analýzy v tomto kódě.
Nápověda: Důležité je vybrat správnou abecedu. Jsou na výběr dvě, jedna kóduje i mezery a druhá ne. :)
Náročnost: tajna_zprava_2.txt je náročnější pro dešifrování jelikož byl text vygenerován LLM a d

**Automatická analýza:**
- Načti zašifrovaný text
- Program najde opakující se n-gramy
- Vypočítá pravděpodobnou délku klíče (Kasiski analýza)
- Rozdělí text na skupiny podle pozice
- Provede frekvenční analýzu pro každou skupinu
- Automaticky nebo interaktivně odvodí klíč

**Výstup:**
- Tabulka opakujících se n-gramů
- Kandidáti na délku klíče
- Frekvenční histogramy pro každou pozici
- Odvozený klíč
- Dešifrovaný text

## 📁 Struktura projektu

```
XUDZK/
├── main.py                      # Hlavní vstupní skript
├── README.md                    # Tento soubor
├── pyproject.toml               # Konfigurace balíčku
└── vigenere_cipher/             # Hlavní balíček
    ├── constants/               # Konstanty (abecedy, frekvence)
    │   ├── abeceda.py
    │   └── distribuce_abecedy.py
    ├── main/                    # Základní funkce
    │   ├── encrypt.py           # Šifrování
    │   ├── decrypt.py           # Dešifrování
    │   ├── analyse_encrypted_text.py  # Kasiski analýza
    │   └── frequency_analyses.py      # Frekvenční analýza
    ├── scripts/                 # Spustitelné skripty
    │   ├── encrypt_decrypt/
    │   │   ├── run_encrypt_decrypt.py
    │   │   ├── encrypt.py
    │   │   ├── decrypt.py
    │   │   └── qa.py
    │   └── break_cipher/
    │       └── run_break_cipher.py
    └── utils/                   # Pomocné funkce
        ├── encrypt_decrypt.py
        ├── breaking.py
        ├── frequency_analyses.py
        └── input.py
```

## 🔬 Použití jako knihovna

Můžeš také importovat funkce přímo do svého kódu:

```python
from vigenere_cipher.main.encrypt import sifrovani
from vigenere_cipher.main.decrypt import desifrovani
from vigenere_cipher.constants.abeceda import EN_ABECEDA

# Šifrování
zasifrovano = sifrovani("attackatdawn", "lemon", EN_ABECEDA)
print(zasifrovano)  # lxfopvefrnhr

# Dešifrování
desifrovano = desifrovani("lxfopvefrnhr", "lemon", EN_ABECEDA)
print(desifrovano)  # attackatdawn
```

## 🧪 Spuštění modulů přímo

### Šifrování/dešifrování s opakováním:
```bash
python -m vigenere_cipher.scripts.encrypt_decrypt.run_encrypt_decrypt
```

### Lámání šifry:
```bash
python -m vigenere_cipher.scripts.break_cipher.run_break_cipher
```

## 📝 Příklady souborů

Můžeš vytvořit textové soubory a načítat/ukládat do nich:

**tajna_zprava.txt:**
```
ATTACKATDAWN
```

Program se zeptá, jestli chceš načíst ze souboru a automaticky načte obsah.

## 🛠️ Řešení problémů

### ModuleNotFoundError: No module named 'vigenere_cipher'

Ujisti se, že:
1. Máš aktivované virtuální prostředí (`.venv`)
2. Spustil jsi `pip install -e .` z kořenového adresáře
3. Jsi v kořenovém adresáři projektu při spouštění

### Python interpreter v VS Code

Pokud používáš VS Code:
1. Otevři Command Palette (Cmd+Shift+P / Ctrl+Shift+P)
2. Vyber "Python: Select Interpreter"
3. Zvol `.venv/bin/python` (nebo `.venv/bin/python3.10`)

## 👤 Autor

Eliška Kremenová

## 📄 Licence

Proprietary - pouze pro akademické účely
