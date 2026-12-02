import streamlit as st

st.title("Conversor de Temperatura")

opcion = st.selectbox(
    "Selecciona el tipo de conversión:",
    (
        "Celsius a Fahrenheit",
        "Fahrenheit a Celsius",
        "Celsius a Kelvin",
        "Kelvin a Celsius",
    ),
)

temperatura = st.number_input("Ingresa la temperatura:", value=0.0)

if opcion == "Celsius a Fahrenheit":
    resultado = round((temperatura * 9 / 5) + 32, 2)
    st.write(f"{temperatura} °C son {resultado} °F")

elif opcion == "Fahrenheit a Celsius":
    resultado = round((temperatura - 32) * 5 / 9, 2)
    st.write(f"{temperatura} °F son {resultado} °C")

elif opcion == "Celsius a Kelvin":
    resultado = round(temperatura + 273.15, 2)
    st.write(f"{temperatura} °C son {resultado} K")

elif opcion == "Kelvin a Celsius":
    resultado = round(temperatura - 273.15, 2)
    st.write(f"{temperatura} K son {resultado} °C")

print("Conversor de temperatura ejecutado correctamente.")