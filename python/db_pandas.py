import sqlalchemy as alc
import pandas as pd

secret = 'Pipetc77'
engine = alc.create_engine(f'postgresql+psycopg2://postgres:{secret}@localhost:5432/test2')
query = """
SELECT t.transaction_id, u.username, c.category_name, t.amount, t.transaction_type, t.transaction_date
FROM transactions t
JOIN users u ON t.user_id = u.user_id
JOIN categories c ON t.category_id = c.category_id;
"""
df = pd.read_sql_query(query,engine)
print(df.head(25))


