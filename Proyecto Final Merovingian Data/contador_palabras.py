import pandas as pd
import nltk
from collections import Counter

# Descargar recursos necesarios de NLTK (solo una vez)
# nltk.download('punkt')

# Leer el archivo de reseñas
reviews = pd.read_csv('reviews.csv')

# Reemplazar valores NaN en la columna de comentarios
reviews['comments'] = reviews['comments'].fillna('')

# Tokenización de todas las palabras en las reseñas
def tokenize_words(comment):
    words = nltk.word_tokenize(comment.lower())  # Convertir a minúsculas
    return [word for word in words if word.isalpha()]  # Solo palabras alfabéticas

# Aplicar tokenización a cada reseña
reviews['tokenized_comments'] = reviews['comments'].apply(tokenize_words)

# Combinar todas las palabras en una sola lista
all_words = [word for sublist in reviews['tokenized_comments'] for word in sublist]

# Contar la frecuencia de las palabras
word_counts = Counter(all_words)

# Crear un DataFrame con las palabras y sus frecuencias
word_freq_df = pd.DataFrame(word_counts.items(), columns=['Word', 'Frequency'])

# Ordenar el DataFrame por frecuencia en orden descendente
word_freq_df = word_freq_df.sort_values(by='Frequency', ascending=False).reset_index(drop=True)

# Guardar el DataFrame en un archivo CSV
word_freq_df.to_csv('word_frequencies.csv', index=False)

# Mostrar las primeras filas del DataFrame
print(word_freq_df.head(20))
