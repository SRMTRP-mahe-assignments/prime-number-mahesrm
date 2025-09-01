n= int(input("Enter a number: "))

# define a flag variable
flag = False

if n == 0 or n == 1:
    print(n, "is not a prime number")
elif n > 1:
    # check for factors
    for i in range(2, n):
        if (n % i) == 0:
            # if factor is found, set flag to True
            flag = True
            # break out of loop
            break

    # check if flag is True
    if flag:
        print(n, "is not a prime number")
    else:
        print(n, "is a prime number")
