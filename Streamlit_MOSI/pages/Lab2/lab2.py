import components.functions_lab2 as funcs_2
import components.functions as funcs_1
import streamlit as st
import pandas as pd

M = 32


 
def inputDataComprison(i:int):
    comp_a = st.text_input(key =f'comp_el_a{i}', label='a')
    comp_b = st.text_input(key=f'cpmp_el_b{i}', label='b')
    if comp_a and comp_b:
        return int(comp_a), int(comp_b)

comparisons = []

st.sidebar.markdown('''
**Результат лабораторной работы**
**ШИФР-ТЕКСТ**: слелрэтлдюуцйцюбамйцтюфкцъцяфйецсдцнбйемьшецдцтяюфкшлехчехтхпэухшелтюэтблячелктлсчюмяфюцьлкпрлефюхптяецамтцпцеюлкхпелефрпцрйлытцпцехипэтб\n
**РАСШИФРОВАННЫЙ ТЕКСТ**: морозисолнцеденьчудесныйещетыдремлешьдругпрелестныйпоракрасавицапроснисьоткройсомкнутынегойвзорынавстречусевернойаврорызвездоюсевераявись\n
**КЛЮЧ**: (13, 21)
''')

#Вычисление обратного элемента в кольце вычетов
st.title('Вычисление элемента, обратного данному')
element = st.text_input(key='rev_el', label='Введите число')
mod = st.text_input(key='mod', label='Введите модуль')
if element and mod:
    r_element = funcs_2.gcd_ext_rev(int(element), int(mod))
    st.code(body=f'Обратный элемент к {element} в кольце вычетов {mod}: {str(r_element)}' if r_element is not None else 'Обратного элемента не существует')

#Решение сравнений
st.title('Решение сравнений')
a = st.text_input(key='el_a',label='a')
b = st.text_input(key='el_b', label='b')
m = st.text_input(key='el_m', label='m')
if a and b and m:
    resolve = funcs_2.resolve_comparisons(int(a), int(b), int(m))
    st.code(body=f"Решение сравнения  {a}*xmod{m}≡{b}: {resolve}" if resolve else 'Решений нет')

#Решение системы сравнений
st.title('Решение системы сравнений')
for i in range(2):
    st.text(f'Введите данные {i+1} сравнения')
    comp_data = inputDataComprison(i+1)
    if comp_data:
        comparisons.append({
            'a':int(comp_data[0]),
            'b':int(comp_data[1])
        })
mod_comp = st.text_input(key='comp_m', label='модуль сравнения')
if comparisons and mod_comp:
    resolves = funcs_2.resolve_syst_comparsions(comparisons[0]['a'], comparisons[1]['a'], comparisons[0]['b'], comparisons[1]['b'], int(mod_comp))
    st.markdown(f'''
    Сравнение:\n
        ({comparisons[0]['a']}x + y)mod{mod_comp} ≡ {comparisons[0]['b']}\n
        ({comparisons[1]['a']}x + y)mod{mod_comp} ≡ {comparisons[1]['b']}
    **Решение:**
    {resolves}
''')



#Частотный анализ текста
st.title("Частотный анализ текста")
text = st.text_input(key = 'crypt_text', label='Введите текст')
dict_frequency = funcs_2.frequency_crypt(text)
dataframe_frequency= pd.DataFrame((list(dict_frequency.items())), columns=['Буква', 'Частота'])
st.table(dataframe_frequency)
sorted_dict= funcs_2.sorted_frequency(dict_frequency)
if len(sorted_dict)>2:
    st.text(f'Часто встречающиеся буквы: {sorted_dict[0], sorted_dict[1]}')




#Расшифрование текста перебором
st.title('Расшифрование текста')

#Чтение файла
text_crypt = ''
button_read_file = st.button(key='read_file', label='Чтение текста из файла')
with open('./pages/Lab2/text.txt', 'r', encoding='utf-8') as file:
    text_crypt += file.read()
# button_input = st.button(key='input', label='Ввод текста')
# if button_input:
#     text_crypt = st.text_input(key='text_crypt', label='Введите текст для  взлома')
st.write(text_crypt)
button_hack = st.button('Начать взлом')
with open('./pages/Lab2/hacking_lab2.txt', 'r', encoding='utf-8') as file:
    st.download_button("Скачать файл", file, key="download_hack")
if text_crypt and button_hack:
    funcs_2.hack_message(text_crypt)
