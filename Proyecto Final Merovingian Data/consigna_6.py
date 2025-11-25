import pandas as pd
import numpy as np

# Leer el archivo CSV
listings = pd.read_csv('listings.csv', dtype={'id': str})

# Verificar que las columnas necesarias estén presentes
required_columns = {'id', 'number_of_reviews', 'review_scores_rating', 'host_is_superhost'}
if required_columns.issubset(listings.columns):
    # Filtrar solo superhosts
    superhost_listings = listings[listings['host_is_superhost'] == 't']
    
    # Llenar valores nulos y convertir tipos
    superhost_listings['number_of_reviews'] = superhost_listings['number_of_reviews'].fillna(0).astype(int)
    superhost_listings['review_scores_rating'] = superhost_listings['review_scores_rating'].fillna(0).astype(float)
    
    # Calcular puntaje logarítmico por propiedad
    superhost_listings['final_score'] = superhost_listings['review_scores_rating'] * np.log1p(superhost_listings['number_of_reviews'])
    
    # Seleccionar las 10 mejores propiedades según puntaje logarítmico
    top_listings = superhost_listings.sort_values(by='final_score', ascending=False).head(10)

    # Filtrar las columnas necesarias
    top_listings_filtered = top_listings[['id', 'host_name', 'review_scores_rating', 'number_of_reviews', 'final_score']]

    # Mostrar resultados
    print("Top 10 propiedades según puntaje logarítmico:")
    print(top_listings_filtered)

    # Guardar el DataFrame filtrado en un archivo CSV
    top_listings_filtered.to_csv('top_listings.csv', index=False, encoding='utf-8-sig')
else:
    print(f"El archivo no contiene todas las columnas requeridas: {required_columns}")
