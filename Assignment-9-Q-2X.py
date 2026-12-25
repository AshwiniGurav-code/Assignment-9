# WAP which contains one function ChkGreater() that accepts two numbers and prints the greater number.

def ChkGreater(num1, num2):                             #User-defined function
    if num1 > num2:
        return num1
     
    elif num2 > num1:
        return num2
       
    else:
        return "Both numbers are equal."       

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result=ChkGreater(num1, num2)                       #Function call
    print(result,"is greater.")

if __name__ == "__main__":
    main()


#OUTPUT:
#C:\Users\Win-10\Desktop\Python\Assignment-9>python Assignment-9-Q-2X.py
#Enter first number: 10
#Enter second number: 20
#20 is greater.
