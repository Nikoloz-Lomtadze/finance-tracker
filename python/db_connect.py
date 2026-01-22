import psycopg2 as pg2

secret = "Pipetc77"
sql_file_path = r'C:\Users\nikol\OneDrive\Desktop\Finance_Tracker\sql\finance_Tracker_Query.sql'

try:
    conn = pg2.connect(
        dbname="test2",
        user="postgres",
        password=secret,
    )
    cur = conn.cursor()
    print("Connection successful")

    with open(sql_file_path, 'r') as r:
        sql = r.read()
    cur.execute(sql)
    conn.commit()
    print("SQL file executed successfully")

   
except Exception as e:
    print("Something went wrong:", e)

finally:

    if 'cur' in locals():
        cur.close()
    if 'conn' in locals():
        conn.close()





