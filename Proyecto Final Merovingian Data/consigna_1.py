import pandas as pd
import matplotlib.pyplot as plt
import geopandas as gpd

# Leer los archivos de datos
listings_summary = pd.read_csv("listings.csv")
neighbourhoods = gpd.read_file("neighbourhoods.geojson")

# 1. Ordenar los grupos vecinales alfabéticamente por la columna 'neighbourhood'
neighbourhoods = neighbourhoods.sort_values(by='neighbourhood').reset_index(drop=True)

# 2. Asignar un ID único a cada fila basado en el orden
neighbourhoods['neighbourhood_group'] = neighbourhoods.index + 1  # El índice empieza en 0, sumamos 1 para que inicie en 1.

# 3. Asegurarse de que los barrios de listings_summary estén en el mismo formato
listings_summary['neighbourhood'] = listings_summary['neighbourhood'].str.strip()

# 4. Contar el número de alquileres por barrio
alquileres_por_barrio = listings_summary.groupby('neighbourhood').size()

# 5. Asignar un nombre a la serie
alquileres_por_barrio.name = 'alquileres_count'

# 6. Unir los datos de alquileres por barrio con los datos de los barrios
neighbourhoods = neighbourhoods.set_index('neighbourhood').join(alquileres_por_barrio).reset_index()

# 7. Ordenar la tabla en orden descendente según la cantidad de alquileres
neighbourhoods = neighbourhoods.sort_values(by='alquileres_count', ascending=False)

# 8. Guardar la tabla en un archivo CSV
neighbourhoods[['neighbourhood', 'alquileres_count']].to_csv("alquileres_por_barrio.csv", index=False, encoding='utf-8-sig')

# 9. Asignar colores en función de la cantidad de alquileres (intensidad)
norm = plt.Normalize(neighbourhoods['alquileres_count'].min(), neighbourhoods['alquileres_count'].max())
cmap = plt.get_cmap("YlOrRd")  # Paleta de colores amarillo a rojo
colores = [cmap(norm(val)) for val in neighbourhoods['alquileres_count']]

# 10. Crear el gráfico
fig, ax = plt.subplots(figsize=(12, 12))  # Ajusta el tamaño del gráfico

# 11. Dibujar los barrios sobre el mapa y asignar colores según la cantidad de alquileres
neighbourhoods.plot(ax=ax, color=colores, edgecolor='black')

# 12. Añadir etiquetas de texto para los nombres de los barrios
for idx, row in neighbourhoods.iterrows():
    # Obtener el centroide del polígono para posicionar el texto
    centroid = row['geometry'].centroid
    ax.text(centroid.x, centroid.y, row['neighbourhood'], fontsize=8, ha='center', va='center', color='black')

# 13. Añadir una barra de color para indicar la intensidad de los alquileres
sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
sm.set_array([])
cbar = fig.colorbar(sm, ax=ax)
cbar.set_label('Número de Alquileres')

# 14. Añadir un título
plt.title("Cantidad de alquileres en los barrios de Paris", fontsize=14)

# Ocultar ejes
ax.set_axis_off()

# Mostrar el gráfico
plt.show()
