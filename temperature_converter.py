
def celsius_to_fahrenheit(c):
    return(c*9/5)+32
def celsius_to_kelvin(c):
    return c+273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def fahrenheit_to_kelvin(f):
    return (f - 32) * 5/9 + 273.15

def kelvin_to_celsius(k):
    return k - 273.15

def kelvin_to_fahrenheit(k):
    return (k - 273.15) * 9/5 + 32

print("Temperature Converter")
print("Available units: Celsius (C), Fahrenheit (F), Kelvin (K)")
from_unit = input("Enter the unit you are converting from (C/F/K): ").upper()
value = float(input("Enter the temperature value: "))
to_unit = input("Enter the unit you want to convert to (C/F/K): ").upper()

result = None

if from_unit == "C":
    if to_unit == "F":
        result = celsius_to_fahrenheit(value)
    elif to_unit == "K":
        result = celsius_to_kelvin(value)
    else:
        result = value

elif from_unit == "F":
    if to_unit == "C":
        result = fahrenheit_to_celsius(value)
    elif to_unit == "K":
        result = fahrenheit_to_kelvin(value)
    else:
        result = value

elif from_unit == "K":
    if to_unit == "C":
        result = kelvin_to_celsius(value)
    elif to_unit == "F":
        result = kelvin_to_fahrenheit(value)
    else:
        result = value

else:
    print("Invalid unit entered.")
if result is not None:
    print(f"{value}°{from_unit} = {round(result, 2)}°{to_unit}")