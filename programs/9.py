import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline

def evaluate(model, X, y, title):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    print(title)
    print("Mean Squared Error:", mean_squared_error(y_test, predictions))
    print("R-squared:", r2_score(y_test, predictions))
    limits = [y_test.min(), y_test.max()]
    plt.figure(figsize=(10, 6))
    plt.scatter(y_test, predictions)
    plt.plot(limits, limits, color="red")
    plt.xlabel("Actual")
    plt.ylabel("Predicted")
    plt.title(title)
    plt.show()

boston = pd.read_csv("BostonHousing.csv")
boston.columns = boston.columns.str.lower()
evaluate(LinearRegression(), boston.drop(columns="medv"), boston["medv"],
         "Linear Regression - Boston Housing")

auto = pd.read_csv("auto-mpg.csv", na_values="?")
model = make_pipeline(SimpleImputer(strategy="mean"),
                      PolynomialFeatures(degree=2, include_bias=False), LinearRegression())
evaluate(model, auto[["horsepower", "weight"]], auto["mpg"], "Polynomial Regression - Auto MPG")
