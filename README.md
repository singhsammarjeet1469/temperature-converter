# Temperature Converter (Python)

## Project Description
This is a simple Python program that converts temperatures between **Celsius, Fahrenheit, and Kelvin**. The program uses functions for each conversion and provides a menu-driven interface.

## Features
- Convert Celsius to Fahrenheit and Kelvin
- Convert Fahrenheit to Celsius and Kelvin
- Convert Kelvin to Celsius and Fahrenheit
- Menu-driven program
- Handles invalid menu choices
- Handles invalid number input
- Prevents negative Kelvin values
- Runs continuously until the user chooses to exit

## Functions Used

- `celsius_to_fahrenheit(c)`
- `celsius_to_kelvin(c)`
- `fahrenheit_to_celsius(f)`
- `fahrenheit_to_kelvin(f)`
- `kelvin_to_celsius(k)`
- `kelvin_to_fahrenheit(k)`

## Requirements

- Python 3.x

## How to Run

1. Save the program as `temperature_converter.py`
2. Open Terminal or Command Prompt.
3. Navigate to the project folder.
4. Run the program:

```bash
python temperature_converter.py
```

## Sample Output

```
==================================================
      TEMPERATURE CONVERTER
==================================================

1. Celsius
2. Fahrenheit
3. Kelvin
4. Exit

Enter your choice (1-4): 1
Enter temperature: 25

Results:
Celsius    : 25.0 °C
Fahrenheit : 77.0 °F
Kelvin     : 298.15 K
--------------------------------------------------
```

## Formula Used

### Celsius
- Fahrenheit = (C × 9/5) + 32
- Kelvin = C + 273.15

### Fahrenheit
- Celsius = (F − 32) × 5/9
- Kelvin = (F − 32) × 5/9 + 273.15

### Kelvin
- Celsius = K − 273.15
- Fahrenheit = (K − 273.15) × 9/5 + 32

## Author

**Sammarjeet Singh**

## License

This project is for educational purposes.
