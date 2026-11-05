#Problem 3 : Temperature Converter
def celsius_to_fahrenheit(c, round_to = 1):
    return round(c * 9 / 5 + 32, round_to) 

def fahrenheit_to_celsius(f, round_to = 1):
    return round((f - 32) * 5 / 9, round_to)

print("  °C  |   °F")
print("------+------")
for c in range(0, 101, 20):
    print(f"{c:5} | {celsius_to_fahrenheit(c):6}")

print("98.6°F = ", fahrenheit_to_celsius(98.6), "°C")  
print("Round trip 37°C: ", fahrenheit_to_celsius(celsius_to_fahrenheit(37)))
print("Test (round-to = 3): 98.7°F = ", fahrenheit_to_celsius(98.7, round_to = 3), "°C")  
print("A default argument is useful here because most of the time people only want 1 decimal place for temperatures, so they don't have to type it out every time.")