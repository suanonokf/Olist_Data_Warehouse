from sqlalchemy import create_engine
from sqlalchemy.engine import URL
import pandas as pd

def make_url(database_name):
    return URL.create(
        "mssql+pyodbc",
        host="localhost",
        database=database_name,
        query={
            "driver":"ODBC Driver 18 for SQL server",
            "TrustServerCertificate": "yes",
            "Trusted_Connection":"yes"
        }
    )

DB_NAME = "olist"
engine = create_engine(make_url(DB_NAME))

sql =(
    """
    SELECT dim_customers.state AS customer_state,
        dim_sellers.state AS sellers_state,
        dim_products.weight_g AS product_weight,
        fact_order_items.freight_value AS freight_value
    FROM fact_order_items,dim_customers,dim_sellers,dim_products
    WHERE fact_order_items.customer_id = dim_customers.customer_id AND fact_order_items.seller_id = dim_sellers.seller_id
        AND fact_order_items.product_id = dim_products.product_id
    """
)

df = pd.read_sql(sql, con=engine)
df.to_csv("data.csv")