from components.functions import decoder, coder
import streamlit as st
import time
most_frequent = ['о', 'е', 'а', 'и', 'т', 'н','с','р','в','к','м','д','п','у','я',"ы","з","ь","б","г","ч","й","х","ж","ю","ш","ц","щ","э","ф"]
main_text = 'слелрэтлдюуцйцюбамйцтюфкцъцяфйецсдцнбйемьшецдцтяюфкшлехчехтхпэухшелтюэтблячелктлсчюмяфюцьлкпрлефюхптяецамтцпцеюлкхпелефрпцрйлытцпцехипэтб'
#Вычисление НОД
def gcd(a,b):
    while b:
        a,b = b, a%b
    return a
#Расширенный алгоритм Евклида+ поиск обратного
def gcd_ext(a,b):
    if gcd(a,b)!=1:
        return None
    if b ==0:
        return 1,0
    else:
        x1, y1 = gcd_ext(b, a%b)
        x= y1
        y= x1- (a // b) * y1 
        return x,y
    
def gcd_ext_rev(a, b):
    if gcd_ext(a,b) == None:
        return None
    a_rev, _ = gcd_ext(a,b)
    if  a_rev< 0:
        a_rev+=b
    return a_rev
#Решение сравнения
def resolve_comparisons(a,b,m):
    d = gcd(a,m)
    resolves = []
    if d ==1:
        x= gcd_ext_rev(a,m)
        x = x*b -  m*((x*b)//m)
        resolves.append(int(x))
    if (d >1 and b%d ==0):
            b/=d
            a/=d
            m/=d
            x0 = gcd_ext_rev(a,m)
            x0 = x0*b - m*((x0*b)//m)
            for i in range(d):
                resolves.append(int(x0+m*i))
    return resolves

#Решение системы сравнений
def resolve_syst_comparsions(a1, a2, b1, b2, m):
    a = a1 - a2
    b = b1-b2
    if a <0:
        a *= (-1)
        b *= (-1)
    resolves = resolve_comparisons(a, b, m)
    if len(resolves)==0:
        return None
    keys = []
    for i in range(len(resolves)):
        x = resolves[i]
        b = b1 - a1*x
        y = resolve_comparisons(1, b, m)[0]
        if y:
            keys.append((x,y))
    if keys:
        return keys
    else:
        return None

#Частотный анализ
def frequency_crypt(s: str):
    s = s.replace('ё','е')
    set_s = set(s)
    dict_chars = {}
    for c in set_s:
        dict_chars[c]= s.count(c)/len(s)
    return dict_chars
def sorted_frequency(dict):
    return sorted(dict, key = dict.get, reverse=True)

#Взлом шифра

#Функция декодирования
def decode(numbers, key, m):
   a = key[0]
   b = key[1]
   if(gcd_ext(a,m)):
      a_rev = gcd_ext_rev(a, m)
      return list(map(lambda y: (a_rev*(y-b))% m if isinstance(y, int) else y, numbers))
   else:
      return None

def analys_keys(a1, a2, b1, b2, m, text):
    result = ''
    keys = resolve_syst_comparsions(a1, a2, b1, b2, m)
    if keys:
            for key in keys:
                numbers = decode(coder(text), key, 32)
                if numbers == None:
                    message = 'Ошибка: нет обратного элемента к a'
                else:
                    message = decoder(numbers)
                result += f'Ключ: {key}; Пары букв:({decoder([a1])}, {decoder([a2])})/({decoder([b1])}, {decoder([b2])}); Сообщение: {message};\n'
    return result

def hack_message(text:str):
    with open('./pages/Lab2/hacking_lab2.txt', 'w', encoding='utf-8') as file:
        array_letters = sorted_frequency(frequency_crypt(text))
        for i in range(len(most_frequent)-1):
            char1 = most_frequent[i]
            char2 = most_frequent[i+1]
            a1 = coder(char1)[0]
            a2 = coder(char2)[0]
            for j in range(3):
                if i+j+1 == len(array_letters):
                    break
                if i <2:
                    first, second = array_letters[i+j], array_letters[i+j+1]
                else:
                    first, second = array_letters[i+j-2], array_letters[i+j-1]
                st.markdown(f'Предположение: буквы (**{char1}, {char2}**) соответствуют буквам шифр-текста (**{first}, {second}**) ')
                b1 = coder(first)[0]
                b2 = coder(second)[0]
                res =  f'{analys_keys(a1, a2, b1, b2, 32, text) + analys_keys(a1, a2, b2, b1, 32, text)}'
                st.code(body=res if res else 'Система сравнений не имеет решений')
                file.write(res)
                time.sleep(1.3)



