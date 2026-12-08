# Olist E-Commerce Data Warehouse

This project transforms the Brazilian E-Commerce Public Dataset by Olist from a set of raw CSV files into a structured Star Schema Data Warehouse for optimized analytical querying.

## 1. Data Schema Evolution

### Original Dataset Schema (Relational/Flat)
The original dataset consists of several interconnected CSV files with a relational structure:
- **Customers**: Customer IDs, unique IDs, zip codes, cities, and states.
- **Orders**: Order IDs, customer IDs, order status, and timestamps (purchase and delivery).
- **Order Items**: Mapping between orders and products, including price and freight.
- **Products**: Product IDs, categories, and dimensions (weight, height, width, length).
- **Sellers**: Seller IDs and their geographic locations.
- **Geolocation**: Zip code prefixes mapped to latitude and longitude.
- **Reviews**: Review IDs, order IDs, and scores.

### Data Warehouse Schema (Star Schema)
The data is transformed into a **Star Schema** to separate quantitative data (Facts) from descriptive data (Dimensions).

#### Dimension Tables (`dim_`)
- **`dim_customers`**: Unique customer attributes, including location details (city, state, zip code).
- **`dim_sellers`**: Unique seller attributes, including location details (city, state, zip code).
- **`dim_products`**: Product specifications and category names.
- **`dim_dates`**: A specialized time dimension containing attributes like year, quarter, month, day, and day of week, linked via a `date_key` (YYYYMMDD).

#### Fact Table (`fact_`)
- **`fact_order_items`**: The central table containing quantitative metrics. It stores the `price`, `freight_value`, and `review_score` directly, while linking to dimensions via foreign keys.

---

## 2. Toolstack & Workflow

The following tools were used to architect, clean, and load the data warehouse:

### Data Processing & Cleaning
- **Python**: The primary language for the ETL process.
- **Pandas**: Used for data manipulation, cleaning missing values, handling duplicates, and performing complex joins/merges.
- **Jupyter Notebooks**: Utilized for iterative development, data exploration, and verifying merge consistency.

### Database & Orchestration
- **Microsoft SQL Server**: The target relational database for the Data Warehouse.
- **SQLAlchemy**: The SQL toolkit and Object-Relational Mapper (ORM) used to bridge Python and SQL Server.
- **pyodbc**: The ODBC driver enabling connectivity between the Python environment and the SQL Server instance.

### Workflow Summary
1. **Extraction**: Raw CSVs were loaded into Pandas DataFrames.
2. **Transformation**: 
   - Columns were filtered and renamed to match the warehouse model.
   - A custom Date Dimension was generated from all available timestamps.
   - Location data was denormalized directly into the Customer and Seller dimensions.
   - Review scores were integrated directly into the Fact table.
3. **Loading**: Data was pushed to SQL Server using `to_sql`, with specific handling for `IDENTITY_INSERT` on primary keys to maintain surrogate key integrity.
