from preprocessing import load_and_clean_data

def test_no_negative_fares():
    df = load_and_clean_data()
    assert (df["fare_amount"] > 0).all(), "Found negative or zero fares!"
    print("PASS: No negative fares")

def test_no_negative_distance():
    df = load_and_clean_data()
    assert (df["distance_km"] > 0).all(), "Found zero or negative distance!"
    print("PASS: No negative distances")

def test_passenger_count_range():
    df = load_and_clean_data()
    assert df["passenger_count"].between(1, 6).all(), "Passenger count out of range!"
    print("PASS: Passenger count within valid range")

def test_no_missing_values():
    df = load_and_clean_data()
    assert df.isnull().sum().sum() == 0, "Found missing values!"
    print("PASS: No missing values")

if __name__ == "__main__":
    test_no_negative_fares()
    test_no_negative_distance()
    test_passenger_count_range()
    test_no_missing_values()
    print("\nAll tests passed!")