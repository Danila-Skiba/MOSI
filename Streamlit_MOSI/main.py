import streamlit as st

nav = [
    st.Page("pages/Lab1/lab1.py", title = 'Шифр Цезаря/Лабораторная 1'),
    st.Page("pages/Lab2/lab2.py", title = 'Криптоанализ аффионного шифра/Лабораторная 2'),
    st.Page("pages/Lab3/lab3.py", title = "Модель открытого текста")
]

pg = st.navigation(nav)
pg.run()