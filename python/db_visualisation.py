import sqlalchemy as alc
import pandas as pd
import matplotlib.pyplot as plt

secret = 'abs' # ENTER YOUR DATABASE PASSWORD HERE
database_name = 'test2' #ENTER YOUR DATABASE NAME HERE
engine = alc.create_engine(f'postgresql+psycopg2://postgres:{secret}@localhost:5432/{database_name}') #created engine to connect to database

def income_expense_pie(engine, username, month=None, year=None): ##Function which shows us income and expense percentenge on pie diagram
    query = f"""Select t.transaction_type, sum(t.amount) as total from transactions t
join users u on t.user_id = u.user_id
where u.username ='{username}'
"""
    if month and year:
        query += f"and extract(month from t.transaction_date) = {month} "
        query += f"and extract(year from t.transaction_date) = {year} "
    query += "group by t.transaction_type"
    df = pd.read_sql_query(query, engine)
    plt.figure(figsize=(6,6))
    plt.pie(df['total'], labels=df['transaction_type'], autopct="%1.1f%%", startangle=90, colors=["#B9D9E8","#6593B4"])
    plt.title('Income vs Expense', fontweight='bold', fontname='arial')
    plt.show()

def categories_expenses_pie(engine, username, month=None, year=None): ##Shows us expenses by categories / month and year is optional
    query = f"""Select c.category_name, sum(t.amount) as total from transactions t
join categories c on t.category_id = c.category_id
join users u on t.user_id = u.user_id
where username = '{username}' 
"""
    if month and year:
        query += f"and extract(month from t.transaction_date) = {month} "
        query += f"and extract(year from t.transaction_date) = {year} "
    query += "group by c.category_name having c.category_name != 'income'"
    df = pd.read_sql_query(query, engine)
    plt.figure(figsize=(6,6))
    plt.pie(df['total'], labels=df['category_name'], autopct="%1.1f%%", startangle=90, colors=["#6050DC","#D52DB7","#FF2E7E","#FF6B45","#FFAB05"])
    plt.title('Expenses by categories', fontweight='bold', fontname='arial')
    plt.show()

def income_years(engine, username): #diagrams of our incomes by years
    query = f"""select extract(year from t.transaction_date) as year, sum(amount) as total from transactions t
join users u on t.user_id = u.user_id
where u.username = '{username}'
group by year
order by year
limit 5
"""
    df = pd.read_sql_query(query, engine)
    df['year'] = df['year'].astype(int)
    plt.figure(figsize=(5,5))
    plt.bar(df['year'], df['total'], color=['#6050DC', '#D52DB7', '#FF2E7E', '#FF6B45', '#FFAB05'])
    plt.xlabel('Year')
    plt.ylabel('Total Income')
    plt.title(f'Total Income per Year for {username}', fontweight='bold')
    plt.xticks(df['year'])
    plt.show()

# ----------- USING THIS FUNCTIONS

# categories_expenses_pie(engine,'john.doe1',1,2026)
# income_years(engine,'john.doe1')
# categories_expenses_pie(engine,'john.doe1',1,2026)