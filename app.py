import streamlit as st

st.title("Conversor de Temperatura")

temp = st.number_input("Ingresa la temperatura:", value=0.0)

opcion = st.selectbox(
    "Selecciona la conversión:",
    (
        "Celsius a Fahrenheit",
        "Fahrenheit a Celsius",
        "Celsius a Kelvin",
        "Kelvin a Celsius",
    ),
)

if opcion == "Celsius a Fahrenheit":
  resultado = round((temp * 9 / 5) + 32, 2)
  st.success(f"{temp} °C equivalen a {resultado} °F")
  st.caption("Fórmula: (°C × 9/5) + 32")

elif opcion == "Fahrenheit a Celsius":
  resultado = round((temp - 32) * 5 / 9, 2)
  st.success(f"{temp} °F equivalen a {resultado} °C")
  st.caption("Fórmula: (°F − 32) × 5/9")

elif opcion == "Celsius a Kelvin":
  resultado = round(temp + 273.15, 2)
  st.success(f"{temp} °C equivalen a {resultado} K")
  st.caption("Fórmula: °C + 273.15")

elif opcion == "Kelvin a Celsius":
  resultado = round(temp - 273.15, 2)
  st.success(f"{temp} K equivalen a {resultado} °C")
  st.caption("Fórmula: K − 273.15")

print("Conversor de temperatura ejecutado correctamente.")

st.caption("Desarrollado por [Anthony Riera] - 2024")