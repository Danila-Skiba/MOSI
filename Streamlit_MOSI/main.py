import streamlit as st

nav = [
    st.Page("pages/Lab1/lab1.py", title = 'Шифр Цезаря/Лабораторная 1'),
    st.Page("pages/Lab2/lab2.py", title = 'Криптоанализ аффионного шифра/Лабораторная 2'),
    st.Page("pages/Lab3/lab3.py", title = "Модель открытого текста"), 
    st.Page("pages/Lab4/Lab4.py", title = "Шифрование с открытым ключом. Алгоритм RSA"), 
    st.Page("pages/Lab5/lab5.py", title= "Криптоанализ шифра RSA"), 
    st.Page("pages/Lab6/lab6.py"), 
    st.Page("pages/Lab7/lab7.py")
]

pg = st.navigation(nav)
pg.run()