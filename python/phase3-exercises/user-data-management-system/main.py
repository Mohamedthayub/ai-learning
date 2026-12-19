import json
import sys
from pathlib import Path
import re 


def validateName(name):
    if(not name):
        print("Name should not be empty")
        return False
    if(len(name) < 3):
        print("Name should not be less than 3 character")
        return False

    return True

def validateEmail(email):
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.fullmatch(pattern, email))

    
    
def validateUserAge(age):
    try:
        age = int(age)
    except ValueError:
        print("Age must be a valid number")
        return False    
    if(age < 1 or age > 100):
        print("Age should not be less than  1 and greater than 100")
        return False
    return True

def  validateRole(role):
    if(not role):
        print("Role should not be empty")
        return False
    if (len(role) < 2):
        print("Role should not be less than 2 character")
        return False
    return True

def validateUserId(userId):
    userId = int(userId)
    if(not userId):
        print("Please provide userId")
        return  False
    if (userId):
        with open('users.json','r') as file:
            users = json.load(file)
            users = [user for user in users if user['Id'] == userId]
            if len(users) == 0:
                print("user deoe not exist in this Id")
                return False
            
    return True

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
       

def load_users():
    file_path = Path('users.json')
    if not file_path.exists():
        return []

    with open (file_path, "r",encoding="utf-8") as  file:
        return  json.load(file)
    
def save_users(users):
    with open("users.json","w",encoding='utf-8') as file:
        json.dump(users,file,indent=4)

    
def show_all_users():
    users = load_users()

    if not users:
        print("No users found")
        return 
    
    for user in users:
        print(user)

    
def create_user(name,email,age,role):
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

def search_user_by_name(username):
    username = username.strip().casefold()
    if not username:
        print("Search name cannot be empty")
        return 

    with open ('users.json','r', encoding="utf-8") as file:
        users = json.load(file)
    matching_users = [
        user for user in users 
        if username in user['Name'].casefold()
    ]
    if matching_users:
        print('\n Matching Users:')
        for user in matching_users:
            print(f'{users["Id"]}. {user["Name"]}')
    else:
        print("Not matching users found")
        
def show_users_count():
    with open('users.json', 'r') as file:
        users = json.load(file)
        print(f"Total Registered Users: {len(users)}")  

def search_users_by_id(user_id):
    with open ('users.json','r') as file:
        users = json.load(file)
    user  = next((user for  user in users if user["Id"] == int(user_id)),None)
    if user:
        print("User Found")
        
        for key,value in  user.items():
            print(f"{key}: {value}")
    else:
        print("User not Found")

def delete_user(userId):
    file_path = Path('users.json')
    userId = int(userId)
    ask = input("Are you sure you want to delete Ahmed? (yes/no) :")
    if(ask.strip()  == "yes"):
        with open (file_path, 'r') as file:
            users = json.load(file)                            
            users = [user for user in users if user['Id'] != userId]
            print("User deleted successfully !")
        with open (file_path,'w') as file:
            json.dump(users,file,indent=4)
    else:
        print("User deletion cancelled")
        return

def exit_app():
    print("Thank you for using User Management System!")
    print("Goodbye!")

def update_user(userId):
    userId = int(userId)
    file_path  = Path('users.json')
    with open (file_path ,'r') as file:
        users = json.load(file)
    for user in users:
        if user['Id'] == userId:
            
            print("1. Update Name")
            print("2. Update Email")
            print("3. Update Age")
            print("4. Update Role")
            command = int(input("What do you want to change ? "))

            if(command == 1):
                newName = input("Enter the new Name :")
                if(validateName(newName)):
                    for user in users:
                        if user["Id"] == userId:
                           user["Name"] = newName
                           print("User name updated Successfully")
                           break
            if(command == 2):
                newEmail  = input("Enter the new Email :") 
                if(not validateEmail(newEmail)):    
                    print("Invalid Email")
                else:     
                    for user in users:
                        if user["Id"] == userId:
                            user["Email"] = newEmail
                            print("User Email updated Successfully")
                            break
            if(command == 3):
                newAge = int(input("Enter the newAge :"))
                if(validateUserAge(newAge)):
                    for user in  users:
                        if(user["Id"] == userId):
                            user["Age"] = newAge
                            print("User Age updated Successfully")
                            break
            if(command == 4):
                newRole = input("Enter the new Role :")
                if(validateRole(newRole)):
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
    commands = ["show","add","count","findUserById","exit","update","delete","search"];
    print(f"What do you wanna do ${commands}")
    command = input("Enter the command :").strip()
    if(command == "show"):
        showAllUsers()
    if(command == "add"):
        name = input("Enter the name   :")
        email = input("Enter the email :")
        age = input("Enter the age     :")
        role = input("Enter the role of the user :")
        isValid = validateName(name) and validateEmail(email) and validateUserAge(age) and validateRole(role);
        if(isValid):
            createUser(name,email,age,role)
    if(command == "count"):
        showUsersCount()
    if(command == "findUserById"):
        userId = input("Enter the User ID :")
        isValidId = validateUserId(userId)
        if(isValidId):
            searchUsersById(userId)
    if(command == "update"):
        userId  = input("Enter the id to update the user :")
        isValid = validateUserId(userId)
        if(isValid):
            updateUser(userId)
    if(command == "delete"):
        userId = input("Enter the id to delete the user :")
        isValidId = validateUserId(userId) 
        if(isValidId):
            deleteUser(userId)
    if(command == "sea99rch"):
        username = input("Enter the name :").strip().lower()
        searchUserByName(username)
    if(command == "exit"):
        exitApp()

        exit()
main()

