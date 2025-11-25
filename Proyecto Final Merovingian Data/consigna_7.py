import duckdb
import pandas as pd

# Cargar los DataFrames de pandas
listings_summary = pd.read_csv('listings_summary.csv')
reviews = pd.read_csv('reviews.csv')
calendar = pd.read_csv('calendar_processed.csv')

# Ejecutar la consulta SQL sobre los DataFrames
query = """
WITH top_users AS (
    SELECT reviewer_id, COUNT(*) AS review_count
    FROM reviews
    GROUP BY reviewer_id
    ORDER BY review_count DESC
    LIMIT 3
),
listings_by_top_users AS (
    SELECT DISTINCT r.listing_id
    FROM reviews r
    INNER JOIN listings_summary l ON r.listing_id = l.id
    WHERE r.reviewer_id IN (SELECT reviewer_id FROM top_users)
),
listing_prices_january_2023 AS (
    SELECT c.listing_id, c.date, c.price, c.available
    FROM calendar c
    INNER JOIN listings_by_top_users l ON c.listing_id = l.listing_id
    WHERE c.date BETWEEN '2023-01-01' AND '2023-01-31'
)
SELECT lp.listing_id, 
       AVG(lp.price) AS average_price, 
       SUM(CASE WHEN lp.available = 't' THEN 1 ELSE 0 END) AS available_days,
       l.host_name,l.name
FROM listing_prices_january_2023 lp
LEFT JOIN listings_summary l ON lp.listing_id = l.id 
GROUP BY lp.listing_id, l.host_name, l.name
ORDER BY lp.listing_id;
"""

# Ejecutar la query utilizando DuckDB
result = duckdb.query(query).df()

# Mostrar los resultados
print(result)

# Guardar el resultado en un archivo CSV
result.to_csv('alquileres_rankeados_enero_2023.csv', index=False)

