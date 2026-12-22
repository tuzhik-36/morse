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
            try:
                result.append(morse[letter])
            except KeyError:
                print('Ошибка: неизвестный символ', letter)
                return None

        lines.append(' '.join(result))

    return '\n'.join(lines)


def save_result(text):
    encoded_text = encode_text(text)

    if encoded_text is None:
        return None

    date = datetime.now().strftime('%Y-%m-%d_%H-%M-%S-%f')
    filename = 'result_' + date + '.txt'

    with open(filename, 'w') as file:
        file.write(encoded_text)

    return filename


if __name__ == '__main__':
    text = input('Введите текст: ')
    filename = save_result(text)

    if filename is not None:
        print('Результат сохранён в файл:', filename)
    else:
        print('Файл не создан из-за ошибки ввода.')
