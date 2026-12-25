# WAP which contains one function ChkGreater() that accepts two numbers and prints the greater number.

def ChkGreater(num1, num2):                             #User-defined function
    if num1 > num2:
        print(num1, "is greater than", num2)
    elif num2 > num1:
        print(num2, "is greater than", num1)
    else:
        print("Both numbers are equal.")        

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    ChkGreater(num1, num2)                              #Function call

if __name__ == "__main__":
    main()




#OUTPUT:
#C:\Users\Win-10\Desktop\Python\Assignment-9>python Assignment-9-Q-2.py
#Enter first number: 10
#Enter second number: 20
#20 is greater than 10
