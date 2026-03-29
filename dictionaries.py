# dictionaries = a collection of {key:value} pairs ordered and changeable. No duplicates

capitals = {
    "RWANDA":"Kigali",
    "BURUNDI": "Bujumbura",
    "Uganda": "Kampala",
    "Kenya": "Nairobi",
    "Tanzania": "Dar salam"
}
#print(capitals.get("BURUNDI"))
#capitals.update({"USA":"Washington DC"})
#capitals.update({"USA":"Detroit"})
#capitals.pop("USA")
#capitals.popitem()
#capitals.clear()
#for key in capitals.keys():
#    print(key)
#values = capitals.values()
#for value in capitals.values():
#    print(value)
items = capitals.items()
for key, value in capitals.items():
    print(f"{key}: {value}")
