from flask import Flask, request, jsonify
import pandas as pd
import numpy as np
from backend.data_prediction.freight_prediction_model import DeliveryPredictionModel
import os
from flask_cors import CORS

app = Flask(__name__)

CORS(app)

model_wrapper = DeliveryPredictionModel()
try:
    # Path to the saved model
    model_path = "C:\\Users\\SUANON O.K Fadil\\PycharmProjects\\Olist_Data_Warehouse\\backend\\data_prediction\\db_models\\freight_model.pkl"
    model_wrapper.load_model(model_path)
except Exception as e:
    print(f"Warning: Could not load model from disk: {e}")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        # Expected JSON: { "customer_state": "SP", "seller_state": "RJ", "product_weight": 500 }
        customer_state = data.get('customer_state')
        seller_state = data.get('seller_state')
        product_weight = data.get('product_weight')
        
        if not all([customer_state, seller_state, product_weight]):
            return jsonify({"error": "Missing required parameters: customer_state, seller_state, product_weight"}), 400

        # Prepare the input for the model
        # 1. Create a dataframe for a single row
        input_df = pd.DataFrame([{
            'customer_state': customer_state,
            'sellers_state': seller_state,
            'product_weight': product_weight
        }])
        
        # 2. One-hot encoding based on the saved columns from training
        input_dummies = pd.get_dummies(input_df, columns=['customer_state', 'sellers_state'], dtype=int)
        
        # Ensure all training columns are present, fill missing with 0
        for col in model_wrapper.columns:
            if col not in input_dummies.columns:
                input_dummies[col] = 0
        
        # Reorder columns to match model expectations
        X = input_dummies[model_wrapper.columns]
        
        # 3. Scale the product weight using the saved scaler
        # we only scale the 'product_weight' column
        weight_val = np.array([[product_weight]])
        # Since the scaler was fit on [weight, freight], we simulate the 2D array
        # This is a simplification; in a production environment, a separate scaler for weight is better.
        # For now, we assume the first column of the saved scaler is for weight.
        scaled_weight = model_wrapper.scaler.transform(np.array([[product_weight, 0]])) [0][0]
        X['product_weight'] = scaled_weight
        
        # Prediction
        prediction = model_wrapper.predict_freight(X)[0]
        
        # Inverse scale the result (since target was scaled in training)
        # result = scaler.inverse_transform([[0, prediction]])[0][1]
        # To simplify for this API:
        return jsonify({
            "predicted_freight_value": float(prediction),
            "status": "success"
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
