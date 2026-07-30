import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from preprocessing import load_and_clean_data

def train_fare_model(df):
    features = ["distance_km", "hour", "passenger_count", "month", "day"]
    X = df[features]
    y = df["fare_amount"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print(f"Training samples: {X_train.shape[0]}")
    print(f"Testing samples: {X_test.shape[0]}")
    print(f"Mean Absolute Error: ${mae:.2f}")
    print(f"R² Score: {r2:.3f}")

    # Actual vs predicted chart
    plt.figure(figsize=(8, 8))
    plt.scatter(y_test, y_pred, alpha=0.3, color="purple")
    plt.plot([0, 200], [0, 200], color="red", linestyle="--")
    plt.title("Actual vs Predicted Fare Amount")
    plt.xlabel("Actual Fare ($)")
    plt.ylabel("Predicted Fare ($)")
    plt.savefig("visuals/actual_vs_predicted.png")
    plt.close()

    # Feature importance
    coefficients = pd.Series(model.coef_, index=features)
    print("\nFeature importance (coefficients):")
    print(coefficients.sort_values(ascending=False))

    return model

if __name__ == "__main__":
    df = load_and_clean_data()
    train_fare_model(df)