def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles * 1.60934

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(pounds):
    return pounds / 2.20462

while True:
    print("\n===== UNIT CONVERTER =====")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Kilograms to Pounds")
    print("6. Pounds to Kilograms")
    print("7. Exit")

    choice = input("\nEnter your choice (1-7): ")

    if choice == "1":
        try:
            km = float(input("Enter value in kilometers: "))
            print(f"{km} km = {km_to_miles(km):.2f} miles")
        except ValueError:
            print("Invalid input. Please enter a number.")
    elif choice == "2":
        try:
            miles = float(input("Enter value in miles: "))
            print(f"{miles} miles = {miles_to_km(miles):.2f} km")
        except ValueError:
            print("Invalid input. Please enter a number.")
    elif choice == "3":
        try:
            celsius = float(input("Enter value in Celsius: "))
            print(f"{celsius} C = {celsius_to_fahrenheit(celsius):.2f} F")
        except ValueError:
            print("Invalid input. Please enter a number.")
    elif choice == "4":
        try:
            fahrenheit = float(input("Enter value in Fahrenheit: "))
            print(f"{fahrenheit} F = {fahrenheit_to_celsius(fahrenheit):.2f} C")
        except ValueError:
            print("Invalid input. Please enter a number.")
    elif choice == "5":
        try:
            kg = float(input("Enter value in kilograms: "))
            print(f"{kg} kg = {kg_to_pounds(kg):.2f} pounds")
        except ValueError:
            print("Invalid input. Please enter a number.")
    elif choice == "6":
        try:
            pounds = float(input("Enter value in pounds: "))
            print(f"{pounds} pounds = {pounds_to_kg(pounds):.2f} kg")
        except ValueError:
            print("Invalid input. Please enter a number.")
    elif choice == "7":
        print("Goodbye! Thank you for using the Unit Converter.")
        break
    else:
        print("Invalid choice. Please enter a number from 1 to 7.")