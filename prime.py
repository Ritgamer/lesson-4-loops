lower = int(input("Enter your lower limit"))
upper = int(input("Enter your upper limit"))
print("The prime number in range of",lower,"and",upper,"are - \n")
for number in range (lower,upper+1):
    if number>1:
        for divisor in range(2,number):
            if number %divisor == 0:
                break
        else:
            print(number)