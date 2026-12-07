import json
from pathlib import Path
def validateInput(name,email,age,role):
    if(not name):
        print("Name should not be empty")
        return False
    if(not email):
        print("Email should not be empty")
        return False
    if(not age):
        print("Age should not be empty")
        return False
    if(not role):
        print("Role should not be empty")
        return False
    return True
        
def createUser(name,email,age,role):
    file_path = Path('users.json')
    
    if file_path.exists():
        with open(file_path , 'r',encoding='utf-8') as file:
            users = json.load(file)
            if isinstance(users,dict):
                users = [users];
    else:
        users = [];

    user_id = max([user["id"] for user in users],default=0) + 1
    user = {
        "id":user_id,
        "name":name,
        "email":email,
        "age":int(age),
        "role":role
    }
    users.append(user)
    with open (file_path,'w',encoding='utf-8') as file:
        json.dump(users,file,indent= 4)
    print("User created  successfully")
    
def main():
    print("Welcome to the User  Management System")
    name = input("Enter the name :")
    email = input("Enter the email :")
    age = input("Enter the age :")
    role = input("Enter the role of the user :")
    isValidate = validateInput(name,email,age,role)
    if(isValidate):
        createUser(name,email,age,role)

main()
