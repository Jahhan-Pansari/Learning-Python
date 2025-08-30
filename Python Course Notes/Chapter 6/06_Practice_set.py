# this is a practice set for chapter 6

# Q1
# make a program to find the greatest number betweeen 4 user entered number
'''
n1 = int(input("Number 1: "))
n2 = int(input("Number 2: "))
n3 = int(input("Number 3: "))
n4 = int(input("Number 4: "))

if(n1 > n4):
    f1 = n1
else:
    f1 = n4

if (n2 > n3):
    f2 = n2
else:
    f2 = n3

if(f1>f2):
    print(str(f1) + " is the greatest")
else:
    print(str(f2) + " is the greatest")
'''
# Q2
# 

sub1 = int(input("Marks for sub1: "))
sub2 = int(input("Marks for sub2: "))
sub3 = int(input("Marks for sub3: "))


if(sub1<33 or sub2<33 or sub3<33):
    print("You are failed due to 1 subject")

if(sub1+sub2+sub3)/3 < 40:
    print("You are failed due to total marks")

else:
    print("You are pass")
    print("Congartulations")