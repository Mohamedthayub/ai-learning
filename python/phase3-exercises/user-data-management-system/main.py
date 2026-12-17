import json
import sys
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
# def validateUserAge(age):
    
def showAllUsers():
    with open('users.json','r') as file:
        users = json.load(file)
        if(len(users) == 0):
            print("No Users Found")
        else:
            for item in users:
                print("---------------------------------")
                for [key,value] in item.items():
                    print(f"{key}  : {value}")
       

def createUser(name,email,age,role):
    file_path = Path('users.json')
    
    if file_path.exists():
        with open(file_path , 'r',encoding='utf-8') as file:
            try:
                users = json.load(file)
            except json.JSONDecodeError:
                users = []
            
    else:
        users = []
    user_id = max([user["Id"] for user in users],default=0) + 1
    user = {
        "Id":user_id,
        "Name":name,
        "Email":email,
        "Age":int(age),
        "Role":role
    }
    users.append(user)
    with open (file_path,'w',encoding='utf-8') as file:
        json.dump(users,file,indent= 4)
    print("User created  successfully")

def showUsersCount():
    with open('users.json', 'r') as file:
        users = json.load(file)
        print(f"Total Registered Users: {len(users)}")  

def searchUsersById(userId):
    with open ('users.json','r') as file:
        users = json.load(file)
        for user in users:
            if(user["Id"] == userId):
                for [key,value] in user.items():
                    print("User Found !")
                    print(f"{key}  : {value}")
        else:
            print("User Not Found")
            
def exitApp():
    print("Thank you for using User Management System!")
    print("Goodbye!")

def updateUser():
    file_path  = Path('users.json')
    with open ('users.json','r') as file:
        users = json.load(file)
        # print(users)
    userId = int(input("Enter user ID : "))
    for user in users:
        if user['Id'] == userId:
            
            print("1. Update Name")
            print("2. Update Email")
            print("3. Update Age")
            print("4. Update Role")
            command = int(input("What do you want to change ? "))

            if(command == 1):
                newName = input("Enter the new Name :")
                for user in users:
                    if user["Id"] == userId:
                        user["Name"] = newName
                        print("User name updated Successfully")
                        break
            if(command == 2):
                newEmail  = input("Enter the new Email :") 
                for user in users:
                    if user["Id"] == userId:
                        user["Email"] = newEmail
                        print("User Email updated Successfully")
                        break
            if(command == 3):
                newAge = int(input("Enter the newAge :"))
                for user in  users:
                    if(user["Id"] == userId):
                        user["Age"] = newAge
                        print("User Age updated Successfully")
                        break
            if(command == 4):
                newRole = input("Enter the new Role :")
                for user in users:
                    if user["Id"] == userId:
                        user["Role"] = newRole
                        print("User Role updated Successfully")
                        break
    with open (file_path,'w',encoding='utf-8') as file:
        json.dump(users,file,indent= 4)
def main():
    print("Welcome to the User  Management System")
    print("----------------------------------------")
    commands = ["show","add","count","findUserById","exit","update"];
    print(f"What do you wanna do ${commands}")
    command = input("Enter the command :").strip()
    if(command == "show"):
        showAllUsers()
    if(command == "add"):
        name = input("Enter the name   :")
        email = input("Enter the email :")
        age = input("Enter the age     :")
        role = input("Enter the role of the user :")
        isValidate = validateInput(name,email,age,role)
        if(isValidate):
            createUser(name,email,age,role)  
    if(command == "count"):
        showUsersCount()
    if(command == "findUserById"):
        id = int(input("Enter the User Id :"))
        searchUsersById(id)
    if(command == "update"):
        updateUser()
    if(command == "exit"):
        exitApp()
        exit()
main()

