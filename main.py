ALPHABET_TO_MORSE = {'A': '.-', 'B': '-...',
                    'C':'-.-.', 'D':'-..', 'E':'.',
                    'F':'..-.', 'G':'--.', 'H':'....',
                    'I':'..', 'J':'.---', 'K':'-.-',
                    'L':'.-..', 'M':'--', 'N':'-.',
                    'O':'---', 'P':'.--.', 'Q':'--.-',
                    'R':'.-.', 'S':'...', 'T':'-',
                    'U':'..-', 'V':'...-', 'W':'.--',
                    'X':'-..-', 'Y':'-.--', 'Z':'--..',
                    '1':'.----', '2':'..---', '3':'...--',
                    '4':'....-', '5':'.....', '6':'-....',
                     '7':'--...', '8':'---..', '9':'----.',
                     '0':'-----', ',':'--..--', '.':'.-.-.-',
                     '?':'..--..', '/':'-..-.', '-':'-....-',
                     '(':'-.--.', ')':'-.--.-'}
MORSE_TO_ALPHABET = {
    '.-': 'A',
    '-...': 'B',
    '-.-.': 'C',
    '-..': 'D',
    '.': 'E',
    '..-.': 'F',
    '--.': 'G',
    '....': 'H',
    '..': 'I',
    '.---': 'J',
    '-.-': 'K',
    '.-..': 'L',
    '--': 'M',
    '-.': 'N',
    '---': 'O',
    '.--.': 'P',
    '--.-': 'Q',
    '.-.': 'R',
    '...': 'S',
    '-': 'T',
    '..-': 'U',
    '...-': 'V',
    '.--': 'W',
    '-..-': 'X',
    '-.--': 'Y',
    '--..': 'Z',
    '.----': '1',
    '..---': '2',
    '...--': '3',
    '....-': '4',
    '.....': '5',
    '-....': '6',
    '--...': '7',
    '---..': '8',
    '----.': '9',
    '-----': '0',
    '.-.-.-': '.',
    '--..--': ',',
    '---...': ':',
    '-.-.-.': ';',
    '..-.-.': '+',
    '-....-': '-',
    '-..-.': '/',
    '..--.-': '_',
    '.--.-.': '@',
    '-...-': '=',
    '-.-.--': '!'
}

choice = input("Do you wish to encode or decode?: ")
message = input("Write your message: ")

def letter_to_morse():
    to_convert = list(message)
    ciphered_output = ''
    for letter in to_convert:
        if letter.upper() in ALPHABET_TO_MORSE:
            ciphered_output += (ALPHABET_TO_MORSE[letter.upper()])
            ciphered_output += " "
        elif letter == " ":
            ciphered_output += "/"

    print(ciphered_output)

def morse_to_text():
    deciphered_output = ""
    to_convert = message
    normalized = to_convert.replace("/", " / ")
    for letter in normalized.split():
        if letter == "/":
            deciphered_output += " "
        elif letter in MORSE_TO_ALPHABET:
            deciphered_output += MORSE_TO_ALPHABET[letter]
    print(deciphered_output)

if choice == "encode":
    letter_to_morse()
elif choice == "decode":
    morse_to_text()



