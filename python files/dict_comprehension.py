# Cities population
city_popul = {
    'New York': 8419600,
    'Los Angeles': 3980400,
    'Chicago': 2716000,
    'Houston': 2328000,
    'Phoenix': 1690000,
    'Smalltown': 15000
}
for key,value in city_popul.items():
    print(f"{key}-------{value}")
min_popul = 5000000
filtered_cities = {
    city: population for city, population in city_popul.items() if population > min_popul
}

print(filtered_cities)