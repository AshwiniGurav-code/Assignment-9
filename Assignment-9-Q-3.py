#WAP which accepts one number and prints square of that number.

def Square(num):                                        #User-defined function
    return num*num  

def main():
    num = int(input("Enter a number: "))
    result = Square(num)                                #Function call
    print("The square of", num, "is", result)

if __name__ == "__main__":
    main()


#OUTPUT:
#C:\Users\Win-10\Desktop\Python\Assignment-9>python Assignment-9-Q-3.py
#5
#The square of 5 is 25