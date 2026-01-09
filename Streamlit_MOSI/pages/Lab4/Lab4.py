import components.functions_lab2 as func2
import pages.Lab4.components.functions as func4
import streamlit as st

st.title("Генерация ключей")
P = st.text_input('Введите p', key='inp_p')
Q = st.text_input('Введите q', key='inp_q')
e_input = st.text_input('Введите e', key='inp_e')
N = 0

if 'keys_rsa' not in st.session_state:
    st.session_state.keys_rsa = {}
st.session_state.cypher_blocks = None
st.session_state.uncypher_blocks = None
st.session_state.e_input = None
st.session_state.d_input = None
keys = st.session_state.keys_rsa
if P and Q:
    P, Q = int(P), int(Q)
    N = P*Q
    generate_keys = st.button('Сгенерировать ключи', key='keys_generate')
    
    if generate_keys:
        st.session_state.keys_rsa = func4.generate_keys(P, Q)

    if e_input:
        st.session_state.e_input = int(e_input)
        if func4.generate_key(st.session_state.e_input, P, Q):
            st.session_state.d_input = func4.generate_key(st.session_state.e_input, P, Q)
            st.session_state.keys_rsa[st.session_state.e_input] = st.session_state.d_input
            st.write(f"{st.session_state.e_input}, {st.session_state.d_input}")


st.divider()



e, d = None, None

if keys:
    select_keys = st.selectbox('Выберите пару ключей (e, d)', list(keys.items()))
    e = select_keys[0]
    d = select_keys[1]

st.title("Шифрование текста")
text = st.text_input("Введите текст шифрования", key='input_code_text')

if text:
    cypherRsa_button = st.button('Зашифровать текст')
    if cypherRsa_button:
        transform_text = func4.transformText(text)
        numbers = func4.codeText(transform_text)
        st.write(numbers)
        blocks = func4.createBlocks(numbers, N)
        if blocks:
            st.write(f"Полученные блоки исходного текста{blocks}")
            st.session_state.cypher_blocks = func4.cypherRsa(blocks, e, N)
if st.session_state.cypher_blocks:
    st.write(f"Зашифрованные блоки: {list(st.session_state.cypher_blocks.values())}")
st.divider()

st.title("Расшифрование текста")
if e and d:
    st.text(f"Ключ расшифрования d: {d}")

uncrypt_blocks = []

blocks_input = st.text_area("Введите блоки через запятую", key='uncypher_input')
if blocks_input:
    uncrypt_blocks = [block.strip() for block in blocks_input.split(', ') if block.strip()]
    st.write(uncrypt_blocks)

if uncrypt_blocks:
    st.session_state.uncypher_blocks = func4.cypherRsa(uncrypt_blocks, d, N)
    if st.session_state.uncypher_blocks:
        unc_text = func4.decodeText(st.session_state.uncypher_blocks)
        st.write(unc_text)



