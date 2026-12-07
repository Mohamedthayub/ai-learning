
def main():
    print("Welcome to the User  Management System")
    name = input("Enter the name :")
    email = input("Enter the email :")
    age = input("Enter the age :")
    role = input("Enter the role of the user :")

    print(name,email,age)

    if(not name or not email  or not age or not role):
        print("Please enter all the details")



main()
