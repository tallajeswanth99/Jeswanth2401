user_name="Jeswanth"
password="J1234@"
user_name=input("Enter username : ")

if user_name=="Jeswanth":
    password=input("Enter password : ")
    if password=="J1234@":
        print("Login successful")
    else:
        print("Wrong Password")
else:
    print("Login failed")
