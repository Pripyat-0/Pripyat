import streamlit as st

st.title("Conversor de Temperatura")

opcion = st.radio(
    "Seleccione el tipo de conversión:",
    ("Celsius a Fahrenheit", "Fahrenheit a Celsius")
)

temperatura = st.number_input("Digite la temperatura:")

if opcion == "Celsius a Fahrenheit":
    resultado = (temperatura * 9/5) + 32
    st.write(f"{temperatura}°C es igual a {resultado:.2f}°F")
else:
    resultado = (temperatura - 32) * 5/9
    st.write(f"{temperatura}°F es igual a {resultado:.2f}°C")
