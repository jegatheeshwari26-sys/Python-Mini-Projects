# House Price Prediction

rooms = int(input("Enter Number of Rooms: "))
hall = int(input("Enter Number of Halls: "))
kitchen = int(input("Enter Number of Kitchens: "))
washroom = int(input("Enter Number of Washrooms: "))
sqft = int(input("Enter Square Feet: "))

if sqft == 500:
    price = 2500000
elif sqft == 1000:
    price = 4500000
elif sqft == 1500:
    price = 6500000
elif sqft == 2000:
    price = 8500000
else:
    price = 10000000

print("\n----- House Details -----")
print("Rooms      :", rooms)
print("Hall       :", hall)
print("Kitchen    :", kitchen)
print("Washroom   :", washroom)
print("Square Feet:", sqft)
print("Estimated House Price : ₹", price)