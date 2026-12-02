import json

with open("data/user.json", "r") as file:
    data = json.load(file)
    data.append({
        "name": "Petar Petrovic",
        "age": 43,
        "height": 195,
        "gender": "male",
    })

    print(data)
    with open("data/user.json", "w") as file:
        json.dump(data, file, indent=4)