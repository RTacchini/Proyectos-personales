import requests
import pandas as pd
from bs4 import BeautifulSoup
import locale
import matplotlib.pyplot as plt

def scrap(url):
    # Realizar la solicitud HTTP
    response = requests.get(url)

    # Verificar que la solicitud fue exitosa
    if response.status_code == 200:
        page_content = response.text
    else:
        print(f"Error al descargar la página: {url}")
        return pd.DataFrame()

    soup = BeautifulSoup(page_content, 'html.parser')

    # Encuentra la tabla en el HTML
    table = soup.find('table')

    # Encuentra todas las filas dentro de la tabla
    rows = table.find_all('tr')

    # Crear una lista para almacenar los datos
    table_data = []

    # Iterar sobre las filas de la tabla
    for row in rows:
        columns = row.find_all('td')
        columns = [col.text.strip() for col in columns]
        table_data.append(columns)

    # Crear un DataFrame con los datos extraídos
    df = pd.DataFrame(table_data, columns=["Columna 1", "Columna 2", "Columna 3", "Columna 4", "Columna 5", "Columna 6", "Columna 7"])

    # Filtrar filas con "< IPC" en la columna 1
    df = df[~df['Columna 1'].str.contains('< IPC', na=False)]

    # Eliminar columnas vacías
    df = df.dropna(axis=1, how='all')

    # Resetear el índice después de filtrar
    df.reset_index(drop=True, inplace=True)

    # Eliminar la primera fila (índice 0)
    df = df.drop(0, axis=0)

    # Eliminar las columnas 3, 4, 5 y 7 (índices 2, 3, 4 y 6)
    df = df.drop(df.columns[[2, 3, 4, 6]], axis=1)

    # Renombrar las columnas específicas
    df = df.rename(columns={
        "Columna 1": "Fecha",
        "Columna 2": "Interanual",
        "Columna 6": "Intermensual"
    })

    # Limpiar las columnas de porcentaje y convertirlas a valores decimales
    df["Interanual"] = df["Interanual"].str.replace('%', '').str.replace(',', '.').astype(float) 
    df["Intermensual"] = df["Intermensual"].str.replace('%', '').str.replace(',', '.').astype(float) 

    return df

def ajustar_tabla():
    # Lista de URLs de diferentes años
    urls = [
        "https://datosmacro.expansion.com/ipc-paises/francia?sector=Vivienda&sc=IPC-V&anio=2024",
        "https://datosmacro.expansion.com/ipc-paises/francia?sector=Vivienda&sc=IPC-V&anio=2023",
        "https://datosmacro.expansion.com/ipc-paises/francia?sector=Vivienda&sc=IPC-V&anio=2022"
    ]

    # Crear un DataFrame vacío para almacenar los datos acumulados
    df_acumulado = pd.DataFrame()

    # Iterar sobre las URLs y concatenar los DataFrames
    for url in urls:
        df = scrap(url)
        df_acumulado = pd.concat([df_acumulado, df], ignore_index=True)

    # Establecer la configuración regional a español para poder parsear las fechas correctamente
    locale.setlocale(locale.LC_TIME, 'es_ES.UTF-8')

    # Convertir la columna 'Fecha' a tipo datetime para ordenarlo correctamente
    df_acumulado['Fecha'] = pd.to_datetime(df_acumulado['Fecha'], format='%B %Y', errors='coerce')

    # Eliminar filas con fechas nulas (en caso de que algunas fechas no se conviertan correctamente)
    df_acumulado = df_acumulado.dropna(subset=['Fecha'])

    # Ordenar el DataFrame por la columna 'Fecha' en orden ascendente
    df_acumulado = df_acumulado.sort_values(by='Fecha', ascending=True)

    # Eliminar duplicados en la columna 'Fecha'
    df_acumulado = df_acumulado.drop_duplicates(subset=['Fecha'])

    # Calcular la inflación acumulada (asumimos que la inflación acumulada comienza en 100)
    df_acumulado['Acumulada'] = ((1 + df_acumulado['Intermensual'] / 100).cumprod() * 100) - 100

    # Limitar la inflación acumulada a 2 decimales
    df_acumulado['Acumulada'] = df_acumulado['Acumulada'].round(3)

    # Resetear el índice después de ordenar
    df_acumulado.reset_index(drop=True, inplace=True)

    # Mostrar el DataFrame acumulado
    print(df_acumulado)
    return df_acumulado

df_acumulado = ajustar_tabla()
# Guardar el DataFrame acumulado en un archivo CSV
# df_acumulado.to_csv('inflacion_vivienda_francia_acumulado.csv', index=False, encoding='utf-8')


# Graficar la inflación interanual a lo largo del tiempo
plt.figure(figsize=(10, 6))

plt.title('Evolución de la Inflación Interanual en Vivienda - Francia')
plt.xlabel('Fecha')
plt.ylabel('Inflación Interanual (%)')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


