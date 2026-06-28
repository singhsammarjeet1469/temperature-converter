# Functions

def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32

def celsius_to_kelvin(c):
    return c + 273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

def fahrenheit_to_kelvin(f):
    return (f - 32) * 5 / 9 + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9 / 5 + 32


print("=" * 50)
print("      TEMPERATURE CONVERTER")
print("=" * 50)

while True:
    print("\n1. Celsius")
    print("2. Fahrenheit")
    print("3. Kelvin")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "4":
        print("Thank you!")
        break

    if choice not in ["1", "2", "3"]:
        print("Invalid choice!")
        continue

    try:
        t = float(input("Enter temperature: "))

        if choice == "1":      # t is Celsius
            print("\nResults:")
            print("Celsius    :", t, "°C")
            print("Fahrenheit :", round(celsius_to_fahrenheit(t), 2), "°F")
            print("Kelvin     :", round(celsius_to_kelvin(t), 2), "K")

        elif choice == "2":    # t is Fahrenheit
            print("\nResults:")
            print("Fahrenheit :", t, "°F")
            print("Celsius    :", round(fahrenheit_to_celsius(t), 2), "°C")
            print("Kelvin     :", round(fahrenheit_to_kelvin(t), 2), "K")

        elif choice == "3":    # t is Kelvin
            if t < 0:
                print("Kelvin cannot be negative!")
                continue

            print("\nResults:")
            print("Kelvin     :", t, "K")
            print("Celsius    :", round(kelvin_to_celsius(t), 2), "°C")
            print("Fahrenheit :", round(kelvin_to_fahrenheit(t), 2), "°F")

    except ValueError:
        print("Please enter a valid number.")

    print("-" * 50)