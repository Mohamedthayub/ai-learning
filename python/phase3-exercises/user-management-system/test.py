# import json 

with  open('users.json','r') as file:
    users = json.load(file)
    for item in  users:
        print("-------------------------------------------")
        for [key,value] in item.items():
            print(f"{key} : {value}")





name = input("Enter the name")
print(name)
