from preprocessing import load_and_clean_data
from eda_visuals import generate_visuals
from fare_prediction import train_fare_model

def main():
    print("=== Uber Ride Analysis Project ===\n")

    df = load_and_clean_data()
    print(f"Loaded and cleaned {df.shape[0]} rides.\n")

    print("Generating visualizations...")
    generate_visuals(df)

    print("\nTraining fare prediction model...")
    train_fare_model(df)

    print("\nProject run complete. Check the 'visuals' folder for all charts.")

if __name__ == "__main__":
    main()