import numpy as np
import pandas as pd
import joblib
import os
from pathlib import Path
import sys
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error
from sklearn.preprocessing import StandardScaler

class DeliveryPredictionModel:
    def __init__(self, model=None):
        self.model = model if model is not None else LinearRegression()
        self.scaler = StandardScaler()
        self.columns = None
        self.project_path = Path(sys.path[0])

    def _data_preprocessing(self):
        data = pd.read_csv("data.csv").drop(columns=['Unnamed: 0'], errors='ignore')
        data = data.dropna()
        data_dummies = pd.get_dummies(data, columns=['customer_state', 'sellers_state'], dtype=int)
        return data_dummies

    def _data_splitting(self):
        data = self._data_preprocessing()
        scaled_values = self.scaler.fit_transform(data[['product_weight', 'freight_value']])
        data['product_weight'] = scaled_values[:, 0]
        data['freight_value'] = scaled_values[:, 1]
        y = data['freight_value']
        X = data.drop(columns=['freight_value'])
        self.columns = X.columns.tolist()
        split_index = int(len(X) * 0.8)
        X_train, X_test = X[:split_index], X[split_index:]
        y_train, y_test = y[:split_index], y[split_index:]
        return X_train, X_test, y_train, y_test

    def training_model(self):
        X_train, X_test, y_train, y_test = self._data_splitting()
        self.model.fit(X_train, y_train)
        preds = self.model.predict(X_test)
        rmse = np.sqrt(mean_squared_error(y_test, preds))
        mae = mean_absolute_error(y_test, preds)
        return rmse, mae

    def predict_freight(self, X):
        # Get the standardized prediction
        std_prediction = self.model.predict(X)
        
        # Inverse transform to get back to original currency scale
        # The scaler was fit on [product_weight, freight_value]
        # To inverse transform the target, we create a dummy array where the 2nd column is the prediction
        dummy_array = np.zeros((len(std_prediction), 2))
        dummy_array[:, 1] = std_prediction
        
        # inverse_transform returns [unscaled_weight, unscaled_freight]
        unscaled_values = self.scaler.inverse_transform(dummy_array)
        
        # Return only the unscaled freight values
        return unscaled_values[:, 1]

    def save_model(self,):
        path = f"{self.project_path}/db_models/freight_model.pkl"
        state = {
            'model': self.model,
            'scaler': self.scaler,
            'columns': self.columns
        }
        joblib.dump(state, path)
        print(f"Model saved to {path}")

    def load_model(self,path):
        state = joblib.load(path)
        self.model = state['model']
        self.scaler = state['scaler']
        self.columns = state['columns']
        print(f"Model loaded from {path}")

if __name__ == "__main__":
    pred_model = DeliveryPredictionModel()
    rmse, mae = pred_model.training_model()
    print(f"Root Mean Square Error = {rmse}")
    print(f"Mean Absolute Error = {mae}")
    pred_model.save_model()
