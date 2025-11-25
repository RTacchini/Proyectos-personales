import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Leer el archivo CSV
listings = pd.read_csv('listings.csv')

# Limpiar la columna 'price' eliminando símbolos y convirtiendo a tipo numérico
listings['price'] = listings['price'].replace({r'\$': '', r',': ''}, regex=True).astype(float)

# Calcular el promedio de los precios
promedio_precios = listings['price'].mean()
print(f"Promedio de precios: ${promedio_precios:.2f}")

# Calcular el promedio ponderado por número de reseñas
precios_ponderados = (listings['price'] * listings['number_of_reviews']).sum()
cantidad_reviews = listings['number_of_reviews'].sum()
promedio_precios_ponderados = precios_ponderados / cantidad_reviews
print(f"Promedio ponderado de precios: ${promedio_precios_ponderados:.2f}")

# Calcular la mediana de los precios
mediana_precios = listings['price'].median()
print(f"Mediana de precios: ${mediana_precios:.2f}")

# Calcular la moda de los precios
moda_precios = listings['price'].mode()[0]
print(f"Moda de precios: ${moda_precios:.2f}")

# Definir los rangos personalizados de precios con un paso de 25
bins = list(range(0, 300, 10))  # Rango de 0 a max precio con intervalos de 10
labels = [f'{i}-{i+10}' for i in bins[:-1]]  # Etiquetas de rango como '0-10', '10-20', ...
listings['price_range'] = pd.cut(listings['price'], bins=bins, labels=labels, right=False)

# Encontrar las posiciones de promedio, ponderado, mediana y moda en el rango de precios
def find_range_position(value, bins, categories):
    range_label = categories[(value >= bins[:-1]) & (value < bins[1:])].values[0]
    return categories.tolist().index(range_label)

avg_range_position = find_range_position(promedio_precios, bins, listings['price_range'].cat.categories)
avg_weighted_range_position = find_range_position(promedio_precios_ponderados, bins, listings['price_range'].cat.categories)
median_range_position = find_range_position(mediana_precios, bins, listings['price_range'].cat.categories)
mode_range_position = find_range_position(moda_precios, bins, listings['price_range'].cat.categories)

# Crear un gráfico de barras para visualizar la distribución de precios
plt.figure(figsize=(10, 6))
sns.countplot(data=listings, x='price_range', palette='Blues', edgecolor='black')

# Añadir líneas de promedio, ponderado, mediana y moda sobre las barras correctas
plt.axvline(avg_range_position, color='red', linestyle='--', linewidth=1.5, label=f'Promedio: ${promedio_precios:.2f}')
plt.axvline(avg_weighted_range_position, color='green', linestyle='-.', linewidth=1.5, label=f'Ponderado: ${promedio_precios_ponderados:.2f}')
plt.axvline(median_range_position, color='purple', linestyle='-', linewidth=1.5, label=f'Mediana: ${mediana_precios:.2f}')
plt.axvline(mode_range_position, color='orange', linestyle=':', linewidth=1.5, label=f'Moda: ${moda_precios:.2f}')

# Opciones de formato del gráfico
plt.title('Distribución de precios', fontsize=16)
plt.xlabel('Rango de precios ($)', fontsize=12)
plt.ylabel('Frecuencia', fontsize=12)
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend()

# Mostrar el gráfico
plt.tight_layout()
plt.show()
