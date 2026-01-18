import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Monte Carlo Ventas de Electrónicos", layout="centered")

st.title("Simulación Monte Carlo - Ventas de Electrónicos")

st.write("""Esta aplicación simula posibles ingresos mensuales usando el método de Monte Carlo.""")

precio = st.number_input("💲 Precio promedio por producto (USD)", 100, 5000, 200)
ventas_diarias = st.number_input("📦 Ventas promedio diarias", 1, 500, 15)
desviacion = st.number_input("📉 Desviación estándar de ventas", 1, 100, 7)
dias = st.number_input("📅 Días del período", 1, 31, 26)
simulaciones = st.number_input("🔁 Número de simulaciones", 1000, 50000, 1700)

ventas_simuladas = np.random.normal(
    loc=ventas_diarias,
    scale=desviacion,
    size=(simulaciones, dias)
)

ventas_simuladas = np.maximum(ventas_simuladas, 0)

ventas_mensuales = ventas_simuladas.sum(axis=1)
ingresos = ventas_mensuales * precio

st.subheader("Resultados de la simulación")
st.write(f"**Ingreso promedio esperado:** ${ingresos.mean():,.2f}")
st.write(f"**Ingreso mínimo simulado:** ${ingresos.min():,.2f}")
st.write(f"**Ingreso máximo simulado:** ${ingresos.max():,.2f}")

fig, ax = plt.subplots()
ax.hist(ingresos, bins=50, color="skyblue", edgecolor="black")
ax.set_title("Distribución de Ingresos Mensuales (USD)")
ax.set_xlabel("Ingresos en USD")
ax.set_ylabel("Frecuencia")

st.pyplot(fig)
