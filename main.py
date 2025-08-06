from converter import celsius_to_farenheit

print("Temperature Converter")

try: 
    celsius = float(input("Enter a temperature in celsius: "))

    farenheit = celsius_to_farenheit(celsius)

    print((f"{celsius} C is equal to {farenheit}F"))

except ValueError:
    print("Invalid input. Please enter a numer.")