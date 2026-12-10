# Made by Minesian. Github: github.com/Minesian

# Nullify
unit1 = None
temp = None
unit2 = None

# the converter
def converter():

# unit1
    unit1 = input("Unit: (C/F/K): " ).upper()
    if unit1 not in ["C", "F", "K"]:
        print("Invalid unit. Please enter C, F, or K.")
        return

# temp
    try:
        temp = float(input("Temperature: " ))
    except ValueError:
        print("Invalid number.")
        return
    if unit1 == "K" and temp < 0:
        print("Kelvin temperature can't be lower than 0.")
        return
    elif unit1 == "C" and temp < -273.15:
        print("Celcius temperature can't be lower than -273.15.")
        return
    elif unit1 == "F" and temp < -459.67:
        print("Farenheit temperatures can't be lower than -459.67.")
        return

# unit2
    unit2 = input("Convert to: (C/F/K): " ).upper()
    if unit2 not in ["C", "F", "K"]:
        print("Invalid unit. Please enter C, F, or K.")
        return

# celsius
    if unit1 == "C":    
        if unit2 == "F":
            result = (temp * 9/5) + 32
        elif unit2 == "K":
            result = temp + 273.15
        else:
            result = temp

# fahrenheit
    elif unit1 == "F":
        if unit2 == "C":
            result = (temp - 32) * 5/9
        elif unit2 == "K":
            result = (temp - 32) * 5/9 + 273.15
        else:
            result = temp

# kelvin
    elif unit1 == "K":
        if unit2 == "C":
            result = temp - 273.15
        elif unit2 == "F":
            result = (temp - 273.15) * 9/5 + 32
        else:
            result = temp
    print(f"{round(result, 2)} {unit2}")

#redo
running = True

while running:

    converter()

    while True:
        again = input("Replay? (y/n): ")
        if again == "y":
            break

        if again == "n":
            running = False
            print("Done.")
            break

        else:  
            print("Invalid input. Please enter 'y' or 'n'.")
