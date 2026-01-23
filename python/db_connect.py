import psycopg2 as pg2

secret = 'abs' #ENTER YOUR DATABASE PASSWORDS HERE
sql_file_path = r'sql/finance_Tracker_Query.sql'#ENTER YOUR SQL PATH HERE

def db_connection(): #connecting to database
    return pg2.connect(
        dbname="test2", #ENTER YOUR DATABASE NAME HERE
        user="postgres", #ENTER YOUR USER NAME HERE
        password=secret,  
    )

def db_execute(conn,file_path): #creating tables,inserts,triggers,procedures
    with conn.cursor() as cur:
        with open(file_path,'r') as sql_file:
            sql =  sql_file.read()
        cur.execute(sql)
    

   
def main(): #connecting and execuding our sql file (combine of function above)
    try:
        with db_connection() as conn:
            print("connection succesfull!!")
            db_execute(conn,sql_file_path)
            print("sql file executed succesfuly")
    except Exception as e:
        print(f"something went wrong: {e}")
    
if __name__ == "__main__":
    main()




