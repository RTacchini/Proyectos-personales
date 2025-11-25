import pandas as pd
import matplotlib.pyplot as plt

# Leer los archivos CSV
calendar = pd.read_csv('calendar.csv')
inflacion = pd.read_csv('inflacion_vivienda_francia_acumulado.csv')

# Convertir la columna 'date' de calendar y 'Fecha' de inflacion a formato datetime
calendar['date'] = pd.to_datetime(calendar['date'])
inflacion['Fecha'] = pd.to_datetime(inflacion['Fecha'])

# Limpiar los precios de 'calendar' (remover símbolos y convertir a número)
calendar['price'] = calendar['price'].replace({r'\$': '', r',': ''}, regex=True).astype(float)

# Agrupar por mes y calcular el precio promedio
calendar['month'] = calendar['date'].dt.to_period('M')  # Agrupar por mes
monthly_prices = calendar.groupby('month')['price'].mean()

# Calcular la variación mensual
monthly_price_variation = monthly_prices.pct_change() * 100  # Variación mensual en porcentaje

# Convertir PeriodIndex a DatetimeIndex para alinear con los datos de inflación
monthly_price_variation.index = monthly_price_variation.index.to_timestamp()

# Alinear las fechas de inflación para que coincidan con las fechas de variación de precios
inflacion.set_index('Fecha', inplace=True)
aligned_inflation = inflacion.reindex(monthly_price_variation.index)

# Convertir los índices a DatetimeIndex si no lo son
monthly_price_variation.index = pd.to_datetime(monthly_price_variation.index)
aligned_inflation.index = pd.to_datetime(aligned_inflation.index)

# Crear un índice común que cubra el rango de ambas series
common_index = pd.date_range(start=min(monthly_price_variation.index.min(), aligned_inflation.index.min()),
                             end=max(monthly_price_variation.index.max(), aligned_inflation.index.max()), freq='MS')

# Reindexar ambos conjuntos de datos al índice común
monthly_price_variation = monthly_price_variation.reindex(common_index)
aligned_inflation = aligned_inflation.reindex(common_index)

# Calcular la variación acumulada
monthly_price_cumulative_variation = monthly_price_variation.cumsum()
monthly_price_cumulative_variation.iloc[0] = 0  # Asegurar que comience en 0

# Alinear la inflación acumulada a la variación intermensual, comenzando igual para el primer mes
aligned_inflation['Acumulada'] = aligned_inflation['Intermensual'].cumsum()

# CORRELACION DE PEARSON
pearson_correlation = monthly_price_variation.corr(aligned_inflation['Intermensual'])
print("Correlación de Pearson:", pearson_correlation)

# CORRELACION DE SPEARMAN
spearman_correlation = monthly_price_variation.corr(aligned_inflation['Intermensual'], method='spearman')
print("Correlación de Spearman:", spearman_correlation)

# Gráfico de la variación mensual de precios y la inflación intermensual
plt.figure(figsize=(10, 6))

plt.bar(monthly_price_variation.index - pd.Timedelta(days=5), monthly_price_variation, color='b', alpha=0.6, label='Variación intermensual', width=10)
plt.bar(aligned_inflation.index + pd.Timedelta(days=5), aligned_inflation['Intermensual'], color='r', alpha=0.7, label='Inflación intermensual', width=10)

plt.title('Variación mensual de precios e inflación Intermensual')
plt.xlabel('Mes')
plt.ylabel('Cambio porcentual (%)')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.legend()

# Configurar el eje X para mostrar mes a mes
plt.xticks(pd.date_range(start=monthly_price_variation.index.min(), 
                         end=monthly_price_variation.index.max(), freq='MS'), 
           rotation=45)

# Mostrar el primer gráfico
plt.show()

print(monthly_price_cumulative_variation)

# Graficar la variación acumulada de precios y la inflación acumulada en otra ventana
plt.figure(figsize=(10, 6))

plt.plot(monthly_price_cumulative_variation.index, monthly_price_cumulative_variation, marker='o', color='b', linestyle='--', linewidth=2, label='Variación acumulada de precios')
plt.plot(aligned_inflation.index, aligned_inflation['Acumulada'], marker='x', color='r', linestyle='-', linewidth=2, label='Inflación acumulada')

plt.title('Variación acumulada de precios e inflación acumulada')
plt.xlabel('Mes')
plt.ylabel('Cambio porcentual (%)')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.legend()

# Configurar el eje X para mostrar mes a mes
plt.xticks(pd.date_range(start=monthly_price_variation.index.min(), 
                         end=monthly_price_variation.index.max(), freq='MS'), 
           rotation=45)

# Mostrar el segundo gráfico
plt.show()


# Graficar la variación acumulada de precios y la inflación acumulada en otra ventana
plt.figure(figsize=(10, 6))

plt.bar(inflacion['Fecha'], inflacion['Intermensual'], color='b', alpha=0.6, label='Inflación intermensual', width=20)
plt.plot(inflacion['Fecha'], inflacion['Interanual'], marker='s', color='g', linestyle='--', linewidth=2, label='Inflación interanual')
plt.plot(inflacion['Fecha'], inflacion['Acumulada'], marker='x', color='r', linestyle='--', linewidth=2, label='Inflación acumulada')

plt.title('Inflación alquiler de viviendas en Francia')
plt.xlabel('Mes')
plt.ylabel('Inflación (%)')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.legend()

# Configurar el eje X para mostrar trimestralmente
# Generar un rango de fechas trimestrales a partir de la fecha inicial y final
plt.xticks(pd.date_range(start=inflacion['Fecha'].min(), end=inflacion['Fecha'].max(), freq='QE'), rotation=45)

# Mostrar el tercer gráfico
plt.show()

