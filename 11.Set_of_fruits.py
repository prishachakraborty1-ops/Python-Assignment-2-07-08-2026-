fruits = {
    "Apple", "Mango", "Banana", "Orange", "Pineapple",
    "Watermelon", "Litchi", "Guava", "Grapes", "Strawberry"
}
summer_fruit = {
    "Mango", "Watermelon", "Litchi", "Grapes", "Strawberry"
}
winter_fruit = {
    "Apple", "Orange", "Guava", "Grapes", "Strawberry"
}
print("All Fruits:", fruits)
print("Summer Fruits:", summer_fruit)
print("Winter Fruits:", winter_fruit)
print("Fruits in both seasons:",
      summer_fruit.intersection(winter_fruit))
print("Only Summer Fruits:",
      summer_fruit.difference(winter_fruit))
print("Present in Summer and Winter but not in Fruits:",
      summer_fruit.intersection(winter_fruit).difference(fruits))
if "Orange" in fruits:
    print("Orange is present in fruits")
else:
    print("Orange is not present in fruits")
if "Pineapple" in summer_fruit:
    print("Pineapple is present in Summer Fruits")
elif "Pineapple" in winter_fruit:
    print("Pineapple is present in Winter Fruits")
else:
    print("Pineapple is not present in Summer or Winter Fruits")