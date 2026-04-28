import json


name = input("Enter name: ")
age = int(input("Enter age: "))

new_user = {"name": name, "age": age}

with open('data.json', 'r') as file:
    data = json.load(file)


data.append(new_user)

with open('data.json', 'w') as file:
    json.dump(data, file, indent=4)

print("User inserted successfully")