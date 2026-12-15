import pandas as pd

def data_generate(data):
    df = pd.read_csv(data)
    X = df.drop("package", axis=1)
    y = df["package"]
    return X,y





