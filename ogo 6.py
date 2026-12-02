age =int(input("age:"))
citizenship =input("citizenship:")

if age >=19:
    if citizenship == "Nigerian":
        print("You are eligible to vote.")
    else:
        print("You must be a Nigerian citizen to vote.")
else:
    print("You are too young to vote.")