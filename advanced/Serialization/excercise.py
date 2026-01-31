import json

data = {
    "nama": "Steven",
    "umur": 20
}

with open("data.json", "w") as file:
    json.dump(data, file)

print("Data disimpan")
