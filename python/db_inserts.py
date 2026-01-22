import psycopg2 as pg2
transactions = [
    (1, 2, 20, 'expense', 'Taxi ride'),
    (1, 3, 45.5, 'expense', 'Lunch at cafe'),
    (2, 1, 500, 'income', 'Salary'),
    (2, 4, 30, 'expense', 'Medicine'),
    (2, 5, 100, 'expense', 'Online course'),
    (1, 6, 70, 'expense', 'Movie tickets')
]
insert_query = 'insert into transactions(user_id, category_id, amount, transaction_type, description) values(%s,%s,%s,%s,%s)'
secret = 'Pipetc77'
try:
    conn = pg2.connect(
        dbname = 'test2',
        user = 'postgres',
        password = secret)
    cur = conn.cursor()
    cur.executemany(insert_query,transactions)
    conn.commit()
    print("information inserted succesfuly")

except Exception as e:
    print(f'something went wrong: {e}')

finally:
    if 'cur' in locals():
        cur.close()
    if 'conn' in locals():
        conn.close()
