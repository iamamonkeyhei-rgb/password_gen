#Pass_gen

import random

ch = "qwertyuiopasdfghjklzxcvbnmAQWERTYUIOPSDFGHJKLZXCVBNM!@#$%^&*-_"

pas = ""

l = int(input("Enter the length of your password"))

for i in range(l):
    r_c = random.choice(ch)
    pas += r_c

print("The password is: \n", pas)