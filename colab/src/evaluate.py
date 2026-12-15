from train import train_scale_fit_data
import numpy as np
from sklearn.metrics import (mean_squared_error,mean_absolute_error,r2_score)

def evaluate(model,y_test, pred):
    mse = mean_squared_error(y_test,pred)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(y_test,pred)
    r2 = r2_score(y_test,pred)

    print(model)

    print("Intercept:", model.intercept_)
    print("Coefficient:", model.coef_)

    print("MSE :", mse)
    print("RMSE:", rmse)
    print("MAE :", mae)
    print("R2  :", r2)


