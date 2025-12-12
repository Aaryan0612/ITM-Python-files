class User:
    def __init__(self, username, password: str):
        self.username = username
        self.__password = password

    def login(self, pwd_attempt):
        return self.__password == pwd_attempt
    
print("-----------SignUP------------------------")
u_name = input("Enter username: ")
u_pwd = input("Enter password: ") 
user = User(u_name, u_pwd)

print("-----------Login------------------------")
input_pass = input(f"Enter password for {u_name}: ")

if user.login(input_pass):
    print("Login successful!")
else:
    print("Login failed! Incorrect password.")

