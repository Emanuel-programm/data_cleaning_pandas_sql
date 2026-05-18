import pandas as pd
from sqlalchemy import create_engine

# Step 1: Load your messy CSV file into Python
file_path = "supermarket.csv"
df = pd.read_csv(file_path)

# Step 2: Clean column names so SQL doesn't break (Replace spaces with underscores and make lowercase)
# Example: "Invoice ID" becomes "invoice_id"
df.columns = df.columns.str.replace(' ', '_').str.lower()
df.columns = df.columns.str.replace('%', 'pct') # Fixes "Tax 5%" to "tax_5pct"

# Step 3: Create a connection string to your local database
# IF YOU USE MYSQL: Uncomment the line below and add your password
# db_url = "mysql+mysqlconnector://root:1234@localhost:3306/practice_db"

# IF YOU USE POSTGRESQL: Uncomment the line below and add your password
# db_url = "postgresql://postgres:YOUR_PASSWORD@localhost:5432/practice_db"

# For this tutorial, let's use MySQL (Make sure you create the database 'practice_db' first in your SQL editor)
db_url = "mysql+mysqlconnector://root:1234@localhost:3306/practisingdb"

# Step 4: Establish the connection engine
engine = create_engine(db_url)

# Step 5: Push the entire DataFrame into SQL as a table named 'supermarket_sales'
# 'if_exists="replace"' means it will create the table fresh if it doesn't exist
df.to_sql(name='supermarket_sales', con=engine, if_exists='replace', index=False)

print("🎉 Success! All 1,000 rows have been successfully pushed to your SQL Database.")