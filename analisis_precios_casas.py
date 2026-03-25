# ============================================================
#  EDA - Análisis de Precios de Casas
#  Dataset: California Housing (scikit-learn)
#  Herramientas: Pandas, Matplotlib, Seaborn
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import fetch_california_housing

# Estilo general de gráficos
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 6)

# ─────────────────────────────────────────
# 1. CARGAR DATOS
# ─────────────────────────────────────────
print("=" * 50)
print("1. CARGANDO DATOS")
print("=" * 50)

datos = fetch_california_housing(as_frame=True)
df = datos.frame

print(f"Filas: {df.shape[0]}  |  Columnas: {df.shape[1]}")
print("\nPrimeras filas:")
print(df.head())

# ─────────────────────────────────────────
# 2. EXPLORACIÓN INICIAL
# ─────────────────────────────────────────
print("\n" + "=" * 50)
print("2. EXPLORACIÓN INICIAL")
print("=" * 50)

print("\nTipos de datos:")
print(df.dtypes)

print("\nResumen estadístico:")
print(df.describe().round(2))

print("\nValores nulos:")
print(df.isnull().sum())

# ─────────────────────────────────────────
# 3. DISTRIBUCIÓN DEL PRECIO
# ─────────────────────────────────────────
print("\n" + "=" * 50)
print("3. DISTRIBUCIÓN DEL PRECIO")
print("=" * 50)

precio_medio = df["MedHouseVal"].mean()
precio_mediana = df["MedHouseVal"].median()
print(f"Precio promedio:  ${precio_medio:.2f} (x100.000 USD)")
print(f"Precio mediana:   ${precio_mediana:.2f} (x100.000 USD)")

plt.figure()
sns.histplot(df["MedHouseVal"], bins=50, kde=True, color="#3498db")
plt.axvline(precio_medio, color="red", linestyle="--", label=f"Promedio: {precio_medio:.2f}")
plt.axvline(precio_mediana, color="green", linestyle="--", label=f"Mediana: {precio_mediana:.2f}")
plt.title("Distribución del precio de las casas")
plt.xlabel("Precio (x100.000 USD)")
plt.ylabel("Frecuencia")
plt.legend()
plt.tight_layout()
plt.savefig("01_distribucion_precio.png", dpi=150)
plt.show()
print("→ Guardado: 01_distribucion_precio.png")

# ─────────────────────────────────────────
# 4. CORRELACIONES
# ─────────────────────────────────────────
print("\n" + "=" * 50)
print("4. CORRELACIONES CON EL PRECIO")
print("=" * 50)

correlaciones = df.corr(numeric_only=True)["MedHouseVal"].sort_values(ascending=False)
print(correlaciones.round(3))

plt.figure()
sns.heatmap(df.corr(numeric_only=True), annot=True, fmt=".2f",
            cmap="coolwarm", linewidths=0.5)
plt.title("Mapa de correlaciones")
plt.tight_layout()
plt.savefig("02_heatmap_correlaciones.png", dpi=150)
plt.show()
print("→ Guardado: 02_heatmap_correlaciones.png")

# ─────────────────────────────────────────
# 5. PRECIO VS INGRESO MEDIO
# ─────────────────────────────────────────
plt.figure()
sns.scatterplot(data=df, x="MedInc", y="MedHouseVal",
                alpha=0.3, color="#9b59b6")
plt.title("Ingreso medio vs Precio de la casa")
plt.xlabel("Ingreso medio del barrio")
plt.ylabel("Precio (x100.000 USD)")
plt.tight_layout()
plt.savefig("03_ingreso_vs_precio.png", dpi=150)
plt.show()
print("→ Guardado: 03_ingreso_vs_precio.png")

# ─────────────────────────────────────────
# 6. PRECIO POR ANTIGÜEDAD DE LA CASA
# ─────────────────────────────────────────
# Crear rangos de antigüedad
df["Antiguedad"] = pd.cut(df["HouseAge"],
                          bins=[0, 10, 20, 35, 52],
                          labels=["0-10 años", "10-20 años", "20-35 años", "35+ años"])

plt.figure()
sns.boxplot(data=df, x="Antiguedad", y="MedHouseVal", palette="Set2")
plt.title("Precio según antigüedad de la casa")
plt.xlabel("Antigüedad")
plt.ylabel("Precio (x100.000 USD)")
plt.tight_layout()
plt.savefig("04_antiguedad_vs_precio.png", dpi=150)
plt.show()
print("→ Guardado: 04_antiguedad_vs_precio.png")

# ─────────────────────────────────────────
# 7. CONCLUSIONES
# ─────────────────────────────────────────
print("\n" + "=" * 50)
print("CONCLUSIONES")
print("=" * 50)
print("""
- El precio promedio es de $206.855 USD (x100.000)
- La variable con MÁS correlación con el precio es el ingreso medio del barrio (0.69)
- Las casas más nuevas NO son necesariamente más caras
- Hay outliers en precios altos que merecen investigación
- El dataset tiene 20.640 registros y 0 valores nulos
""")

print("✓ Análisis completo. Revisá las imágenes generadas en la misma carpeta.")