import streamlit as st

st.title("Conversor de Temperatura")

opcion = st.radio(
    "Seleccione el tipo de conversión:",
    ("Celsius a Fahrenheit", "Fahrenheit a Celsius")
)

temperatura = st.number_input("Digite la temperatura:")

if opcion == "Celsius a Fahrenheit":
    resultado = round((temperatura * 9/5) + 32, 2)
    st.write(f"{temperatura}°C es igual a {resultado}°F")
else:
    resultado = round((temperatura - 32) * 5/9, 2)
    st.write(f"{temperatura}°F es igual a {resultado}°C")

