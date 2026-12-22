
from datetime import datetime

morse = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..',
    'E': '.', 'F': '..-.', 'G': '--.', 'H': '....',
    'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.',
    'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
    'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---',
    '3': '...--', '4': '....-', '5': '.....',
    '6': '-....', '7': '--...', '8': '---..',
    '9': '----.'
}


def encode_text(text):
    words = text.split()
    lines = []

    for word in words:
        result = []
        for letter in word.upper():
            result.append(morse[letter])
        lines.append(' '.join(result))

    return '\n'.join(lines)


def save_result(text):
    date = datetime.now().strftime('%Y-%m-%d_%H-%M-%S-%f')
    filename = 'result_' + date + '.txt'

    with open(filename, 'w') as file:
        file.write(encode_text(text))

    return filename


if __name__ == '__main__':
    text = input('Введите текст: ')
    filename = save_result(text)

    print('Результат сохранён в файл:', filename)

