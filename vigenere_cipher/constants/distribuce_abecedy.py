# Frekvenční analýza angličtiny
# Zdroj: https://pi.math.cornell.edu/~mec/2003-2004/cryptography/subs/frequencies.html

ENGLISH_FREQUENCY = {
    'A': 8.17,
    'B': 1.49,
    'C': 2.78,
    'D': 4.25,
    'E': 12.02,
    'F': 2.23,
    'G': 2.02,
    'H': 6.09,
    'I': 6.97,
    'J': 0.15,
    'K': 0.77,
    'L': 4.03,
    'M': 2.41,
    'N': 6.75,
    'O': 7.51,
    'P': 1.93,
    'Q': 0.10,
    'R': 5.99,
    'S': 6.33,
    'T': 9.06,
    'U': 2.76,
    'V': 0.98,
    'W': 2.36,    
    'X': 0.15,
    'Y': 1.97,
    'Z': 0.07,
}

# Frekvenční analýza češtiny
# Zdroj: https://www.matweb.cz/frekvencni-analyza/
CZECH_FREQUENCY = {
    'A': 9.589269,
    'B': 1.77612,
    'C': 2.999077,
    'D': 3.774841,
    'E': 10.904081,
    'F': 0.17506,
    'G': 0.219812,
    'H': 2.497482,
    'I': 6.686138,
    'J': 2.305759,
    'K': 3.528082,
    'L': 5.720782,
    'M': 3.60545,
    'N': 5.917244,
    'O': 8.029999,
    'P': 3.114961,
    'Q': 0.005933,
    'R': 4.396827,
    'S': 5.58597,
    'T': 5.385289,
    'U': 3.579031,
    'V': 3.952464,
    'W': 0.054266,
    'X': 0.03591,
    'Y': 2.857512,
    'Z': 3.302643,
}

FREKVENCE_MAPPING = {
    "1": ENGLISH_FREQUENCY,
    "2": CZECH_FREQUENCY
}