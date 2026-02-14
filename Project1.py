def determine_time_of_day(hour):
    if hour < 0 or hour > 23:
        print("Invalid hour. Please enter a value between 0 and 23.")
    elif 5 <= hour < 12:
        print("Morning")
    elif 12 <= hour < 17:
        print("Afternoon")
    elif 17 <= hour < 21:
        print("Evening")
    else:
        print("Night")

hour = int(input("Enter the hour (0-23): "))
determine_time_of_day(hour)
