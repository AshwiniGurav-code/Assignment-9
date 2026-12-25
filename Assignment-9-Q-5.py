#WAP which accepts one number and check whether it is divisible by 3 and 5.

def CheckDivisible(num):                                                        #User-defined function
    if num % 3 == 0 and num % 5 == 0:
        return True
    else:
        return False

def main():
    num = int(input("Input: "))
    if CheckDivisible(num):                                                     #Function call  
        print("Output: Divisible by 3 and 5.")
    else:
        print("Output: The number is not divisible by both 3 and 5.")

if __name__ == "__main__":
    main()


#OUTPUT:
#C:\Users\Win-10\Desktop\Python\Assignment-9>python Assignment-9-Q-5.py
#Input: 15
#Output: Divisible by 3 and 5.