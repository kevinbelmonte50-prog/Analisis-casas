🏡 Análisis Exploratorio de Datos (EDA) - Precios de Casas

Este proyecto realiza un Análisis Exploratorio de Datos (EDA) sobre el dataset California Housing, con el objetivo de entender los factores que influyen en el precio de las viviendas.

Se utilizan herramientas de análisis y visualización para extraer insights clave a partir de los datos.

🎯 Objetivos
Comprender la distribución del precio de las viviendas
Identificar variables relevantes
Analizar correlaciones entre variables
Detectar patrones y outliers
Generar visualizaciones claras para interpretación
📊 Dataset
📦 Fuente: sklearn.datasets.fetch_california_housing
📍 Ubicación: California, USA
📏 Registros: 20.640
🧾 Variables: 8 features + 1 variable objetivo
Variables principales:
Variable	Descripción
MedInc	Ingreso medio del barrio
HouseAge	Antigüedad de la vivienda
AveRooms	Promedio de habitaciones
AveBedrms	Promedio de dormitorios
Population	Población del área
AveOccup	Ocupación promedio
Latitude / Longitude	Ubicación geográfica
MedHouseVal	💰 Precio medio de la vivienda
🛠️ Tecnologías utilizadas
Python 3
Pandas
NumPy
Matplotlib
Seaborn
Scikit-learn
⚙️ Instalación
Clonar el repositorio:
git clone https://github.com/kevinbelmonte50-prog
/analisis_precios_casas.py
cd eda-housing
Instalar dependencias:
pip install pandas numpy matplotlib seaborn scikit-learn
Ejecutar el análisis:
python analisis_precios_casas.py
📈 Análisis realizado
1. Carga de datos
Se importa el dataset desde Scikit-learn
Se convierte en DataFrame
2. Exploración inicial
Tipos de datos
Estadísticas descriptivas
Verificación de valores nulos
3. Distribución del precio
Histograma + KDE
Comparación entre media y mediana

📁 Output:

01_distribucion_precio.png
4. Correlaciones
Matriz de correlación
Heatmap visual

📁 Output:

02_heatmap_correlaciones.png
5. Ingreso vs Precio
Scatter plot
Relación directa entre ingreso y valor de vivienda

📁 Output:

03_ingreso_vs_precio.png
6. Precio según antigüedad
Segmentación por rangos de edad
Boxplot para comparar distribuciones

📁 Output:

04_antiguedad_vs_precio.png
📊 Resultados clave
💰 Precio promedio: ~$206.855 USD
📈 Mayor correlación: Ingreso medio (MedInc ≈ 0.69)
🏠 La antigüedad no determina directamente el precio
⚠️ Presencia de outliers en precios altos
✅ Dataset limpio (sin valores nulos)
🧠 Insights importantes
El ingreso del área es el factor más influyente
La relación precio-ingreso es claramente positiva
Hay zonas con precios extremadamente altos que pueden sesgar el análisis
Las variables geográficas podrían aportar aún más valor (no exploradas en profundidad aquí)

📂 Estructura del proyecto
eda-housing/
│
├── analisis_precios_casas.py
├── 01_distribucion_precio.png
├── 02_heatmap_correlaciones.png
├── 03_ingreso_vs_precio.png
├── 04_antiguedad_vs_precio.png
│
└── README.md
🚀 Próximas mejoras
Modelos de Machine Learning (regresión)
Feature engineering
Eliminación de outliers
Análisis geoespacial (mapas)
Dashboard interactivo (Streamlit / Power BI)
🤝 Contribuciones

¡Las contribuciones son bienvenidas! 🙌
Podés hacer fork del repo y enviar un pull request.
