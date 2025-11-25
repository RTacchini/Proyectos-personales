import pandas as pd
import nltk
from wordcloud import WordCloud
from nltk.corpus import stopwords
import matplotlib.pyplot as plt

# Descargar recursos de NLTK (si aún no se han descargado)
# nltk.download('stopwords')
# nltk.download('averaged_perceptron_tagger')

# Cargar el archivo CSV
word_freq_df = pd.read_csv('word_frequencies.csv')

# Crear un conjunto de stopwords para inglés y francés
stop_words = set(stopwords.words('english')).union(set(stopwords.words('french')))

# Asegurarse de que todos los valores en la columna "Word" sean cadenas de texto
word_freq_df['Word'] = word_freq_df['Word'].fillna('').astype(str)

# Función para etiquetar palabras y verificar si son adjetivos
def is_adjective(word):
    tag = nltk.pos_tag([word])[0][1]
    return tag in ['JJ']  # JJ = Adjetivo, JJR = Comparativo, JJS = Superlativo

# Filtrar palabras que no sean stopwords, que sean adjetivos y no estén vacías
filtered_word_freq = word_freq_df[
    (~word_freq_df['Word'].isin(stop_words)) &  # No sea stopword
    (word_freq_df['Word'].apply(is_adjective)) &  # Sea adjetivo
    (word_freq_df['Word'] != '')  # No sea cadena vacía
]

# Mostrar las primeras filas del DataFrame filtrado
print(filtered_word_freq.head(20))

# Convertir el DataFrame a un diccionario con palabras y sus frecuencias
word_freq_dict = dict(zip(filtered_word_freq['Word'], filtered_word_freq['Frequency']))

# Añadir la palabra "Paris" con un tamaño grande (frecuencia elevada)
# word_freq_dict['Paris'] = 1000000  # Frecuencia elevada para que "Paris" sea grande

# Crear la nube de palabras
wordcloud = WordCloud(
    width=800,
    height=400,
    background_color='white',
    colormap='viridis',
    prefer_horizontal=0.9
).generate_from_frequencies(word_freq_dict)

# Mostrar la nube de palabras
plt.figure(figsize=(10, 6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.show()
