def convert_units():
    print("Unit Converter")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")

    choice = input("Enter Choice (1/2): ")

    if choice == "1":
        km = float(input("Enter Kilometers: "))
        miles = km * 0.621371
        print(f"{km} km = {miles:.2f} miles")

    elif choice == "2":
        miles = float(input("Enter Miles: "))
        km = miles / 0.621371
        print(f"{miles} miles = {km:.2f} km")

    else:
        print("Invalid Choice")

convert_units()