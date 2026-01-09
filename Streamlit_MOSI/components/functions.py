import pandas as pd

let_arr_ru = ['а', 'б', 'в', 'г', 'д', 'е', 'ж', 'з', 'и', 'й', 'к', 'л', 'м',
            'н', 'о', 'п', 'р', 'с', 'т', 'у', 'ф', 'х', 'ц', 'ч', 'ш', 'щ', 
            'ъ', 'ы', 'ь', 'э', 'ю', 'я']
dig_dictionary = dict(zip(let_arr_ru, [i for i in range(len(let_arr_ru))]))
reversed_dict = {value: key for key, value in dig_dictionary.items()}
M =32
code_dictionary = [{}]
decode_dictionary = [{}]
hacking_dictionary = [{}]


def transform_word(words):
    return "".join(words.replace(" ", "").lower().replace("ё", "е"))

def coder(words):
    return list(map(lambda x: dig_dictionary[x] if x in dig_dictionary.keys() else x, words))

def decoder(numbers):
    return "".join(list(map(lambda x: reversed_dict[x] if isinstance(x, int) else x, numbers)))

def crypt(numbers, key, m):
    return list(map(lambda x: (x+key) % m if isinstance(x, int) else x, numbers))

def uncrypt(numbers, key, m):
    return list(map(lambda y: (y-key) % m if isinstance(y, int) else y, numbers))

def writeInDiction(dictionary: dict, message, result, key):
    dictionary.append({
        "Сообщение: ": message,
        "Рас(За)шифрованный текст: ": result,
        "Ключ: ": key
    })

def decodeText(text, key, m, dict = decode_dictionary):
    words = transform_word(text)
    code_words = coder(words)
    uncrypt_words = uncrypt(code_words, key, m)
    result = decoder(uncrypt_words)
    writeInDiction(dict, text, result, key)
    return result

def codeText(text, key,m):
    words = transform_word(text)
    code_words = coder(words)
    crypt_words = crypt(code_words, key, m)
    result_words = decoder(crypt_words)
    writeInDiction(code_dictionary, text, result_words, key)
    return result_words

def parseData(data):
    lines = []
    for entry in data:
        if entry:
            line = ", ".join(f"{key} {value}" for key, value in entry.items())
            lines.append(line)
    return lines

def hackingCrypt(crypt):
    for key in range(M):
        decodeText(crypt, key, M, hacking_dictionary)

def transform_word2(words):
    return words.lower().replace("ё","e")

