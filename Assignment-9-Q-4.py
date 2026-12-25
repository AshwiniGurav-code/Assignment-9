#WAP whcih accepts one number and prints cube of that number.

def Cube(num):                                          #User-defined function
    return num*num*num      

def main():
    num = int(input("Input: "))
    result = Cube(num)                                  #Function call
    print("The cube of", num, "is", result)

if __name__ == "__main__":
    main()

#OUTPUT:
#C:\Users\Win-10\Desktop\Python\Assignment-9>python Assignment-9-Q-4.py
#Input: 3
#The cube of 3 is 27