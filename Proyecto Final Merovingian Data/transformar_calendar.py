import pandas as pd

# Leer el archivo CSV
df = pd.read_csv("calendar.csv")

# Eliminar el símbolo '$' y convertir la columna 'price' a tipo float (para compatibilidad con MONEY)
df['price'] = df['price'].replace({r'\$': '', r',': ''}, regex=True).astype(float)

# Verificar las primeras filas del dataframe
print(df.head())

# Guardar el archivo procesado para cargarlo en SQL Server
df.to_csv("calendar_processed.csv", index=False)

