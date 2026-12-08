import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error
from sklearn.preprocessing import StandardScaler
class DeliveryPredictionModel:
    def __init__(self,model:LinearRegression):
        self.model = model
        self.df = None

    def _data_preprocessing(self):
        data=pd.read_csv("data.csv").drop(columns=['Unnamed: 0'])
        data=data.dropna()
        data_dummies = pd.get_dummies(data,columns=['customer_state','sellers_state'],dtype=int)
        return data_dummies

    def _data_splitting(self):
        self.df = self._data_preprocessing()
        data=self.df

        scaler = StandardScaler()
        scaled_data=scaler.fit_transform(pd.DataFrame(data[['product_weight','freight_value']]))
        scaled_df = pd.DataFrame(scaled_data)

        data['product_weight'] = scaled_df[0]
        data['freight_value'] = scaled_df[1]
        y = data['freight_value']
        X = data.drop(columns=['freight_value'])

        split_index = int(len(X)*0.8)
        X_train,X_test = X[:split_index],X[split_index:]
        y_train,y_test = y[:split_index],y[split_index:]

        return X_train,X_test,y_train,y_test

    def training_model(self):
        X_train,X_test,y_train,y_test=self._data_splitting()
        self.model.fit(X_train,y_train)

        preds=self.model.predict(X_test)
        rmse=np.sqrt(mean_squared_error(y_test,preds))
        mae = mean_absolute_error(y_test,preds)

        return rmse,mae

    def predict_freight(self,X):
        return self.model.predict(X)

model = LinearRegression()
pred_model = DeliveryPredictionModel(model)
rmse,mae=pred_model.training_model()
print("Root Mean Square Error = ",rmse)
print("Root Mean Absolute Error = ",mae)