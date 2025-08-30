print("Hello\nYou have to generate a safe password here:")
name = input("What is your name: ")
welcome = "Welcome "
print(welcome + name)

password = input("Please write a password")
lower = 0
upper = 0
for i in password:
    if(i.islower()):
        lower+=1
    else:
        upper+=1
    if upper > 0:
        res=False
        for i in password:
            try:
                int(i)
                res=True
                break
            except:
                res=False
            if str(res) != True:
                attherate = password.count("@")
                if attherate > 0:
                    print("Your password looks secure enough.")
            if str(res) == True:
                attherate = password.count("@")
                if attherate > 0:
                    print("Your password looks secure enough.")