# Iris Flower Classification

sepal_length = float(input("Enter Sepal Length (cm): "))
petal_length = float(input("Enter Petal Length (cm): "))

if petal_length <= 2:
    flower = "Setosa"

elif petal_length <= 5:
    flower = "Versicolor"

else:
    flower = "Virginica"

print("\n----- Iris Flower Classification -----")
print("Sepal Length :", sepal_length, "cm")
print("Petal Length :", petal_length, "cm")
print("Flower Name  :", flower)