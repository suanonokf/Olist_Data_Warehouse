# Olist E-Commerce Data Warehouse & Freight Predictor

This project transforms the Brazilian E-Commerce Public Dataset by Olist from a set of raw CSV files into a structured Star Schema Data Warehouse and implements a Machine Learning pipeline to predict shipping costs.

## 1. Data Architecture

### Original Dataset Schema (Relational/Flat)
The original dataset consists of several interconnected CSV files:
- **Customers**: Customer IDs, unique IDs, zip codes, cities, and states.
- **Orders**: Order IDs, customer IDs, order status, and timestamps.
- **Order Items**: Mapping between orders and products, including price and freight.
- **Products**: Product IDs, categories, and dimensions (weight, height, width, length).
- **Sellers**: Seller IDs and their geographic locations.
- **Geolocation**: Zip code prefixes mapped to latitude and longitude.
- **Reviews**: Review IDs, order IDs, and scores.

### Data Warehouse Schema (Star Schema)
To optimize for analytical querying and Machine Learning, the data was transformed into a **Star Schema**:

#### Dimension Tables (`dim_`)
- **`dim_customers`**: Unique customer attributes, including location details (city, state, zip code).
- **`dim_sellers`**: Unique seller attributes, including location details (city, state, zip code).
- **`dim_products`**: Product specifications and category names.
- **`dim_dates`**: A specialized time dimension containing attributes like year, quarter, month, day, and day of week, linked via a `date_key` (YYYYMMDD).

#### Fact Table (`fact_`)
- **`fact_order_items`**: The central table containing quantitative metrics. It stores `price`, `freight_value`, and `review_score` directly, while linking to dimensions via foreign keys.

---

## 2. Machine Learning Pipeline

### Freight Value Prediction
A regression model was implemented to predict the `freight_value` based on logistics and product characteristics.

- **Target Variable**: `freight_value`
- **Features**: `customer_state`, `seller_state`, and `product_weight_g`.
- **Model**: `LinearRegression` from Scikit-Learn.
- **Preprocessing**: 
    - One-Hot Encoding for categorical state variables.
    - `StandardScaler` for normalizing product weights and target values.
- **Performance**: Achieved a Root Mean Squared Error (RMSE) of approximately **0.6** on standardized data.

---

## 3. System Architecture (Full Stack)

The project is organized into a decoupled architecture:

### Backend (Python/Flask)
- **API**: A Flask server providing a `/predict` endpoint.
- **Model Management**: A `DeliveryPredictionModel` class that handles training, saving/loading of serialized models (`.pkl`), and inverse transformation of scaled predictions.
- **Database**: Microsoft SQL Server managed via SQLAlchemy and PyODBC.

### Frontend (React)
- **User Interface**: A responsive form allowing users to select states and enter product weight.
- **Styling**: A custom color palette (`#654D3E`, `#8D9059`, `#C5C598`) for a professional logistics-themed look.
- **Integration**: Asynchronous API calls to the Flask backend to retrieve real-time predictions.

---

## 4. Toolstack & Workflow

### Technologies
- **Language**: Python 3.x, JavaScript/TypeScript (React).
- **Data Science**: Pandas, NumPy, Scikit-Learn, Joblib.
- **Database**: Microsoft SQL Server.
- **Backend**: Flask, SQLAlchemy, PyODBC.
- **Frontend**: React.js, CSS3.

### Setup & Execution
1. **Database**: Run `create_db.py` to initialize the schema.
2. **Data Loading**: Execute `loading_db.ipynb` to populate dimensions and facts.
3. **Model Training**: Run `freight_prediction_model.py` to generate the `.pkl` model file.
4. **API Server**: 
   ```bash
   cd backend
   pip install -r requirements.txt
   python api/app.py
   ```
5. **Frontend**:
   ```bash
   cd frontend
   npm install
   npm start
   ```
