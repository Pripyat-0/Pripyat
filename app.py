import streamlit as st
st.title("Conversor de Teperatura")
celsius = st.number_input("Digite a temperatura em Celsius:")
fahrenheit = (celsius * 9/5) + 32
st.write(f"{celsius}°C é igual a {fahrenheit}°F")