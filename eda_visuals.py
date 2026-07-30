import matplotlib.pyplot as plt
import seaborn as sns
from preprocessing import load_and_clean_data

def generate_visuals(df):
    sns.set_style("whitegrid")

    # 1. Bar plot: rides by hour
    plt.figure(figsize=(10, 6))
    sns.countplot(data=df, x="hour", hue="hour", palette="viridis", legend=False)
    plt.title("Number of Rides by Hour of Day")
    plt.xlabel("Hour (24-hour format)")
    plt.ylabel("Number of Rides")
    plt.savefig("visuals/rides_by_hour.png")
    plt.close()

    # 2. Line plot: average fare by month
    plt.figure(figsize=(10, 6))
    monthly_fare = df.groupby("month")["fare_amount"].mean()
    sns.lineplot(x=monthly_fare.index, y=monthly_fare.values, marker="o", color="darkorange")
    plt.title("Average Fare Amount by Month")
    plt.xlabel("Month")
    plt.ylabel("Average Fare ($)")
    plt.xticks(range(1, 13))
    plt.savefig("visuals/avg_fare_by_month.png")
    plt.close()

    # 3. Scatter plot: distance vs fare
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df.sample(5000, random_state=42), x="distance_km", y="fare_amount", alpha=0.4, color="teal")
    plt.title("Trip Distance vs Fare Amount")
    plt.xlabel("Distance (km)")
    plt.ylabel("Fare Amount ($)")
    plt.savefig("visuals/distance_vs_fare.png")
    plt.close()

    # 4. Violin plot: fare by passenger count
    plt.figure(figsize=(10, 6))
    sns.violinplot(data=df, x="passenger_count", y="fare_amount", hue="passenger_count", palette="magma", legend=False)
    plt.title("Fare Distribution by Passenger Count")
    plt.xlabel("Number of Passengers")
    plt.ylabel("Fare Amount ($)")
    plt.ylim(0, 60)
    plt.savefig("visuals/fare_by_passengers.png")
    plt.close()

    # 5. Heatmap: day of week vs hour
    plt.figure(figsize=(12, 7))
    pivot_table = df.groupby(["day_of_week", "hour"]).size().unstack()
    day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    pivot_table = pivot_table.reindex(day_order)
    sns.heatmap(pivot_table, cmap="YlOrRd", linewidths=0.5)
    plt.title("Ride Frequency Heatmap: Day of Week vs Hour")
    plt.xlabel("Hour of Day")
    plt.ylabel("Day of Week")
    plt.savefig("visuals/heatmap_day_hour.png")
    plt.close()

    print("All 5 visualizations saved to the 'visuals' folder.")

if __name__ == "__main__":
    df = load_and_clean_data()
    generate_visuals(df)