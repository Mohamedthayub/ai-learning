import json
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


def  is_email_exists(email,users):
    return any(
        user["Email"].casefold() ==  email.strip().casefold()
        for user in users
    )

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
    file_path = Path("users.json")
    userId = int(userId)
    if(not file_path):
        return []
    if(not userId):
        print("Please provide userId")
        return  False
    if (userId):
        try:
            with open(file_path,'r') as file:
                    users = json.load(file)
                    users = [user for user in users if user['Id'] == userId]
                    if len(users) == 0:
                        print("user not found")
                        return False
        except FileNotFoundError:
            print(f"Error: {file_path} was not found")

    return True

def load_users():
    file_path = Path('users.json')
    if not file_path:
        return []
    try:
        with open(file_path,'r',encoding='utf-8') as file:
            users  = json.load(file)

        if not isinstance(users,list):
            print("Invalid  data format. Expected a list of users.")
            return None

        return users
    except FileNotFoundError:
        print(f"Error: {file_path} was not found")

    except json.JSONDecodeError:
        if file_path.stat().st_size == 0:
            return []
        print("Error: users.json contains invalid JSON")
        return  None
    except  OSError  as error:
        print(f"File error : {error}")
        return None
    
def save_users(users):
    file_path = Path('users.json')
    try:
        with open(file_path,"w",encoding='utf-8') as file:
                json.dump(users,file,indent=4)
    except  FileNotFoundError:
        print(f"Error: {file_path} was not found")
    
def show_all_users():
    users = load_users()

    if not users:
        print("No users found")
        return 
    
    for item in users:
        print("-------------------------")
        for [key,value] in item.items():
            print(f"{key} : {value}")
    
def create_user(name,email,age,role):
    file_path = Path('users.json')

    if file_path.exists():
        with open(file_path , 'r',encoding='utf-8') as file:
            try:
                users = json.load(file)
            except FileNotFoundError:
                print(f"Error: {file_path} was not found")
            except json.JSONDecodeError:
                users = []
            
    else:
        users = []

    if is_email_exists(email,users):
        print("Email already registered!")
        return
    
    user_id = max([user["Id"] for user in users],default=0) + 1
    user = {
        "Id":user_id,
        "Name":name,
        "Email":email,
        "Age":int(age),
        "Role":role
    }
    users.append(user)
    save_users(users)
    print("User created  successfully")

def search_user_by_name(username):
    username = username.strip().casefold()
    if not username:
        print("Search name cannot be empty")
        return
    users = load_users()
    matching_users = [
        user for user in users 
        if username in user['Name'].casefold()
    ]
    if matching_users:
        print('\n Matching Users:')
        for user in matching_users:
            print(f"{user['Id']}. {user['Name']}")
    else:
        print("Not matching users found")
        
def show_users_count():
    users = load_users()
    if users is None:
        return 
        
    print(f"Total Registered Users: {len(users)}")  

def find_users_by_id(user_id):
    users = load_users()
    user  = next((user for  user in users if user["Id"] == int(user_id)),None)
    if user:
        print("User Found")
        print("-----------------------------")
        for key,value in  user.items():
            print(f"{key}: {value}")
    else:
        print(f"User not Found {user_id} ")

def delete_user(user_id):
    user_id = int(user_id)
    users = load_users()
    user = next((user for user  in users if user['Id'] == user_id),None)
    if user is None:
        print("User not found")
        return
    ask = input(f"Are you want to delete {user['Name']}? (yes/no) :").strip().casefold()
    if(ask == "yes"):
        users = [
            user for user in users
            if user["Id"] != user_id
        ]
        print("Successfully deleted the user ")
        save_users(users)
    else:
        print("User deletion cancelled")
        return
def exit_app():
    print("Thank you for using User Management System!")
    print("Goodbye!")

def update_user(userId):
    userId = int(userId)
    users = load_users()
    if users is None:
        print("Unable to retrieve user information.")
        return 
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
            elif(command == 2):
                newEmail  = input("Enter the new Email :") 
                if(not validateEmail(newEmail)):    
                    print("Invalid Email")
                elif  is_email_exists(newEmail,users):
                    print("Email already exist")
                    return
                else:     
                    for user in users:
                        if user["Id"] == userId:
                            user["Email"] = newEmail
                            print("User Email updated Successfully")
                            break
            elif(command == 3):
                newAge = int(input("Enter the newAge :"))
                if(validateUserAge(newAge)):
                    for user in  users:
                        if(user["Id"] == userId):
                            user["Age"] = newAge
                            print("User Age updated Successfully")
                            break
            elif(command == 4):
                newRole = input("Enter the new Role :")
                if(validateRole(newRole)):
                    for user in users:
                        if user["Id"] == userId:
                            user["Role"] = newRole
                            print("User Role updated Successfully")
                            break
            else:
                print("Please enter what do you wanna change ")
    save_users(users)
def main():
    print("Welcome to the User  Management System")
    print("----------------------------------------")
    commands = ["show","add","count","find","exit","update","delete","search"];
    print(f"What do you wanna do ${commands}")
    command = input("Enter the command :  ").strip()
    if(command == "show"):
        show_all_users()
    elif(command == "add"):
        name = input("Enter the name   :")
        email = input("Enter the email :")
        age = input("Enter the age     :")
        role = input("Enter the role of the user :")
        isValid = validateName(name) and validateEmail(email) and validateUserAge(age) and validateRole(role);
        if(isValid):
            create_user(name,email,age,role)
    elif(command == "count"):
        show_users_count()
    elif(command == "find"):
        userId = input("Enter the User ID :")
        isValidId = validateUserId(userId)
        if(isValidId):
            find_users_by_id(userId)
    elif(command == "update"):
        userId  = input("Enter the id to update the user :")
        isValid = validateUserId(userId)
        if(isValid):
            update_user(userId)
    elif(command == "delete"):
        userId = input("Enter the id to delete the user :")
        isValidId = validateUserId(userId) 
        if(isValidId):
            delete_user(userId)
    elif(command == "search"):
        username = input("Enter the name :").strip().lower()
        search_user_by_name(username)
    elif(command == "exit"):
        exit_app()
        exit()
    else:
        print("Invalid Command")
        

        
main()

