empty_list = []
print(empty_list)

list_of_numbers = [1, 2, 3, 4, 5]
print(list_of_numbers)

list_of_names = ["Harun", "Al", "Rasyid"]
print(list_of_names)

list_of_mix = ["Harun", 1, "Al", 2, "Rasyid", 3]
print(list_of_mix)

buah = ["apel", "jeruk", "pisang", "mangga"]
print(buah[0])
print(buah[1])
print(buah[2])
print(buah[3])

color = ["red", "green", "blue"]
print(color)
color[0] = "purple"
print(color)

fruits = ["apple", "durian", "jeruk"]
print(fruits)
fruits.append("Dragon Fruit")
print(fruits)
fruits.remove("durian")
print(fruits)
# fruits.remove("jeruk")
# print(fruits)
fruits.pop()
print(fruits)
del fruits[1]
print(fruits)
print(len(fruits))

another_fruits = ["pineapple", "kiwi"]

mix_fruits = fruits + another_fruits
print(mix_fruits)

for fruit in mix_fruits:
    print(fruit)

for i in range(0, len(mix_fruits)):
    print(mix_fruits[i])

if "pineapple" in mix_fruits:
    print("Ada nanas")
else:
    print("Tidak ada nanas")
