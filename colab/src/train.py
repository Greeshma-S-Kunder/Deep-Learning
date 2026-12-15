from data import data_generate
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from model import linear_regression_model, Ridge_model, Lasso_model

def train_scale_fit(X,y):
    X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.3, random_state=42)
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)


    linear_regression_model.fit(X_train_scaled,y_train)
    linear_pred = linear_regression_model.predict(X_test_scaled)

    Ridge_model.fit(X_train_scaled,y_train)
    ridge_pred = Ridge_model.predict(X_test_scaled)

    Lasso_model.fit(X_train_scaled,y_train)
    lasso_pred = Lasso_model.predict(X_test_scaled)

    return linear_pred, ridge_pred, lasso_pred
