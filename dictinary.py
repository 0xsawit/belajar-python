harun = {"name": "Harun Al Rasyid", "age": 23, "address": "Indonesia"}

print(harun)

print(harun["name"])
print(harun["age"])
print(harun["address"])

harun["name"] = "Harun"
print(harun["name"])

del harun["address"]
print(harun)

for key in harun:
    print(key)

for v in harun.values():
    print(v)
