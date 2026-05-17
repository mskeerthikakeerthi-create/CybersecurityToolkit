password = input("Enter Password: ")

if len(password) < 8:
    print("Weak Password")

elif password.isalpha():
    print("Medium Password")

else:
    print("Strong Password")