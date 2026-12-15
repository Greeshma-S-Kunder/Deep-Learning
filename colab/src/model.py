from sklearn.linear_model import (LinearRegression,Ridge,Lasso)
def linear_regression_model():
    linear_model = LinearRegression()
    return linear_model

def Ridge_model():
    ridge_model = Ridge(alpha=1.0)
    return ridge_model

def Lasso_model():
    lasso_model = Lasso(alpha=0.1)
    return lasso_model

