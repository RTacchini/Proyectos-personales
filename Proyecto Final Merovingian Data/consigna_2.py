import pandas as pd
import matplotlib.pyplot as plt

# Cargar el archivo de reseñas
reviews = pd.read_csv('reviews.csv')

# Asegúrate de que la columna 'date' esté en formato datetime
reviews['date'] = pd.to_datetime(reviews['date'])

# Extraer el año de la columna 'date'
reviews['year'] = reviews['date'].dt.year

# Contar la cantidad de reseñas por año
reviews_por_ano = reviews.groupby('year').size()

# Crear el gráfico
plt.figure(figsize=(10, 6))

# Gráfico de barras
plt.bar(reviews_por_ano.index, reviews_por_ano.values, color='skyblue', label='Cantidad de reseñas')

# Línea roja que conecta los puntos de las barras
plt.plot(reviews_por_ano.index, reviews_por_ano.values, color='red', marker='o', linestyle='-', linewidth=2, markersize=6, label='Línea de conexión')

# Añadir título y etiquetas
plt.title('Cantidad de reseñas por año')
plt.xlabel('Año')
plt.ylabel('Cantidad de reseñas')

# Mostrar la leyenda
plt.legend()

# Ajustar los ticks para que se vean mejor
plt.xticks(reviews_por_ano.index, rotation=45)

# Mostrar el gráfico
plt.show()
