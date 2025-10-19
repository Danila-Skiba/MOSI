
import components.functions as functions
import streamlit as st
import json
M = 32
code_dictionary = functions.code_dictionary
decode_dictionary = functions.decode_dictionary
hack_dictionary = functions.hacking_dictionary

st.title("Шифрование текста")
input_text_code = st.text_input(key="code_text", label="Введите текст")
input_key_code = st.text_input('Введите ключ')
result_crypt = ""

code_text_button = st.button("Закодировать текст")
if code_text_button:
    functions.codeText(input_text_code, int(input_key_code), M)
    
if code_dictionary:
    st.code("\n".join(functions.parseData(code_dictionary)))
    lines = functions.parseData(code_dictionary)
    with open ('code.txt', 'w', encoding="utf-8") as file:
        file.write("\n".join(lines))
    with open ('code.txt', 'r', encoding="utf-8") as file:
        st.download_button("Скачать файл", file)
delete_file_code = st.button("Очистить файл")
if delete_file_code:
    functions.code_dictionary = [{}]
    st.rerun()
st.divider()
st.title("Дешифрование текста")
input_text_decode = st.text_input(key = "decode_text",label="Введите текст")
input_key_decode = st.text_input('Введите ключ', key='key_decode')
result_text = "" 

decode_text_button = st.button("Расшифровать текст")
if decode_text_button:
    functions.decodeText(input_text_decode, int(input_key_decode), M)
if decode_dictionary:
    lines_decode = "\n".join(functions.parseData(decode_dictionary))
    st.code(lines_decode)
    with open ('decode.txt', 'w', encoding='utf-8') as file:
        file.write(lines_decode)
    with open ('decode.txt', 'r', encoding='utf-8') as file:
        st.download_button("Скачать файл",file, key="down_decode")

delete_file_decode = st.button("Удалить файл", key="delete_decode")
if delete_file_decode:
    functions.decode_dictionary = [{}]
    st.rerun()
st.divider()

st.title("Взлом шифра")
input_hack_text = st.text_input(key='hack_crypt', label='Введите текст')
hack_button = st.button("Взлом шифра",key="hack_button")

if hack_button:
    functions.hackingCrypt(input_hack_text)
if hack_dictionary:
    lines = "\n".join(functions.parseData(hack_dictionary))
    st.code(lines)
    with open('hacking.txt', 'w', encoding='utf-8') as file:
        file.write(lines)
    with open('hacking.txt', 'r', encoding='utf-8') as file:
        st.download_button("Скачать файл", file, key="download_hack")
clear_file = st.button('Очистить файл', key = 'clear_file_hack')
if clear_file:
    functions.hacking_dictionary = [{}]
    st.rerun()
st.divider()

st.title('Результат работы')
st.markdown("""
**ШИФР-ТЕКСТ**: _ючнухчнсмсмптсйътснэыщщыючпнюьнштъънмьыунэыщбэнъгафаыяснън_\n
**РАСШИФРОВАННЫЙ ТЕКСТ**: _скажикадядяведьнедароммоскваспаленнаяпожаромфранцузуотдана_\n
**КЛЮЧ**: 13\n
**АВТОР И ПРОИЗВЕДЕНИЕ**: Лермонтов М.Ю./Бородино\n
**ЗАШИФРОВАННЫЕ ФАМИЛИЯ И НАЗВАНИЕ**: штэщыъяып оыэысхъы
""")
