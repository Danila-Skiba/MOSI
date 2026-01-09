import random
from components.functions_lab2 import gcd, gcd_ext, gcd_ext_rev

let_arr_ru = ['а', 'б', 'в', 'г', 'д', 'е', 'ж', 'з', 'и', 'й', 'к', 'л', 'м', 'н', 'о', 'п', 'р', 'с', 'т', 'у', 'ф', 'х', 'ц', 'ч', 'ш', 'щ', 'ъ', 'ы', 'ь', 'э', 'ю', 'я', ' ']

let_arr_ru = list(map(lambda x: x.upper(), let_arr_ru))
dig_dictionary = dict(zip(let_arr_ru, [i+10 for i in range(len(let_arr_ru)-1)]))
dig_dictionary[' '] = 99
reversed_dict = {value: key for key, value in dig_dictionary.items()}

def codeText(text:str)->list:
    return "".join(list(map(lambda x: str(dig_dictionary[x]) if x in dig_dictionary.keys() else x, text)))

def decodeText(blocks: dict):
    numbers = "".join(str(x) for x in blocks.values())
    numbers = [int(numbers[i:i+2]) for i in range(0, len(numbers), 2)]
    return "".join(list(map(lambda x: reversed_dict[x] if isinstance(x, int) else x, numbers)))
    

def transformText(text:str)->str:
    text =  text.lower()
    text = text.replace('ё', 'е')
    text = text.upper()
    return text

#Разбиение на блоки
def createBlocks(text: str, N: int) -> list:
    blocks = []
    i = 0
    max_len = len(str(N-1)) 
    
    while i < len(text):
        block_len = min(max_len, len(text) - i)
        block = text[i:i+block_len]
        
        while block_len > 0:
            if len(block) > 1 and block[0] == '0':
                block_len -= 1
                block = text[i:i+block_len]
                continue
                
            if int(block) < N:
                if i + block_len < len(text) and text[i + block_len] == '0':
                    block_len -= 1
                    block = text[i:i+block_len]
                    continue
                break
            
            block_len -= 1
            block = text[i:i+block_len]
        
        if block_len == 0:
            raise ValueError(f"Невозможно создать блок начиная с позиции {i}")
        
        blocks.append(block)
        i += block_len
    
    return blocks

#Бинарный алгоритм возведения в степень
def pow(val,p, m):
    result = 1
    val = val % m

    while p > 0:
        if p % 2 ==1:
            result = (result*val)%m
        val = (val*val)%m

        p = p //2
    return result 


#Генерация e
def generate_e(p:int, q:int) -> int:
    phi = (p-1)*(q-1)
    e = 3

    while(gcd(e, phi)!=1):
        e = random.randint(3, phi-1)
    
    return e

#Шифровка/Дешифровка
def cypherRsa(blocks, e, n):
    cypherblocks = {}
    for i in range(len(blocks)):
        cypherblocks[i] = pow(int(blocks[i]), e, n) 
    return cypherblocks

#Генерация ключей 
def generate_keys(p:int, q:int) -> dict:
    keys = {}
    while(len(keys)<3):
        key_e = generate_e(p, q)
        if key_e not in keys.keys():
            keys[key_e] = gcd_ext_rev(key_e, (p-1)*(q-1))
    return keys

def generate_key(e, p, q):
    d = gcd_ext_rev(e,(p-1)*(q-1))
    if d == None:
        return None
    return d

