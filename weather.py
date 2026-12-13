
def weathercondition():
    try:
        weather = float(input("Enter the temperature:"))

    except ValueError:
        print("Invalid temperature")
        return

    wcondition = input("Enter the weather condition:").lower()

    # Step 1: Check the temperature
    if weather >= 30:
        temperature_status = "Hot"

    elif weather >= 25:
        temperature_status = "Pleasant"

    elif weather >= 15:
        temperature_status = "Cool"

    else:
        temperature_status = "Cold"

    # Step 2: Check the weather condition
    if wcondition == "sunny" or wcondition == "rainy" or wcondition == "cloudy":

        print(temperature_status, "and", wcondition)

    else:
        print("Invalid weather condition")


weathercondition()
