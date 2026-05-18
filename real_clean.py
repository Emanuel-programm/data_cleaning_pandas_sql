import pandas as pd
from sqlalchemy import create_engine

# Step 1: Initialize connection to the database
db_url = "mysql+mysqlconnector://root:1234@localhost:3306/practisingdb"
engine = create_engine(db_url)

# Step 2: Write your extraction query directly into Python
query = """
SELECT invoice_id, branch, city, customer_type, product_line, sales, date, time
FROM supermarket_sales
WHERE sales > 200
"""

# Step 3: Run the query and extract into a pandas dataframe
df = pd.read_sql(query, con=engine)

# Step 4: Advance Pandas Transformation - Merging Date and Time columns into a single unified Timestamp
# Your raw dates look like '1/5/2019' and time looks like '1:08:00 PM'
df['full_datetime'] = pd.to_datetime(df['date'] + ' ' + df['time'], errors='coerce')

# Step 5: Create a new strategic column using Pandas logic: Total revenue categorizations
def segment_revenue(sale):
    if sale > 600:
        return 'Premium Order'
    elif sale > 400:
        return 'High Tier Order'
    else:
        return 'Standard Order'

# Apply the custom rule across the dataset
df['order_segment'] = df['sales'].apply(segment_revenue)

# Step 6: Export the cleanly refined dataset to a local folder for Power BI
df.to_csv("clean_sales_pipeline.csv", index=False)
print("Pipeline complete! 'clean_sales_pipeline.csv' is ready for visualization.")