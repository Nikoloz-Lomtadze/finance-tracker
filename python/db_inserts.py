
import db_connect 

transactions = [
    (1, 2, 20, 'expense', 'Taxi ride'),
    (1, 3, 45.5, 'expense', 'Lunch at cafe'),
    (2, 1, 500, 'income', 'Salary'),
    (2, 4, 30, 'expense', 'Medicine'),
    (2, 5, 100, 'expense', 'Online course'),
    (1, 6, 70, 'expense', 'Movie tickets')
]
insert_query = 'insert into transactions(user_id, category_id, amount, transaction_type, description) values(%s,%s,%s,%s,%s)'



def db_query(conn,query,data): ## inserting into table
    with conn.cursor() as curr:
        curr.executemany(query,data)
        conn.commit()

def main(): #connecting and inserting data
    try:
        with db_connect.db_connection() as conn:
            print("connection succesfull!!")
            db_query(conn,insert_query,transactions)
            print("inserted succefully!!")
    except Exception as e:
        print(f"something went wrong: {e}")

if __name__ == "__main__":
    main()
    
        

