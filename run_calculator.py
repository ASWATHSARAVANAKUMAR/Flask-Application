from math_ops import *

def main():
    print("Choose an operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Square Root")
    print("6. Power")
    print("7. LCM")
    print("8. HCF")
    print("9. Floor")
    print("10. Factorial")

    choice = int(input("\nEnter your choice (1-10): "))

    if choice == 5: 
        a = float(input("Enter number: "))
        print("Result:", sqrt(a))

    elif choice == 9: 
        a = float(input("Enter number: "))
        print("Result:", floor(a))

    elif choice == 10:  
        a = int(input("Enter number: "))
        print("Result:", factorial(a))

    else:
        a = float(input("Enter A: "))
        b = float(input("Enter B: "))

        if choice == 1:
            print("Result:", add(a, b))
        elif choice == 2:
            print("Result:", sub(a, b))
        elif choice == 3:
            print("Result:", mul(a, b))
        elif choice == 4:
            print("Result:", div(a, b))
        elif choice == 6:
            print("Result:", pow(a, b))
        elif choice == 7:
            print("Result:", lcm(int(a), int(b)))
        elif choice == 8:
            print("Result:", hcf(int(a), int(b)))
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()

    # request method : python script end point :http://127.0.0.1:8080
    # http://127.0.0.1:8080?op=add&a=1&b=2
    # request parameters: using request library
    #app.route() method 
    #jwt tokens - learning how to secure apis

    #pymupdf : use it in application check with spelling(personal laptop)
    #prompt 
    #3.11.8 upgrade to 3.12
    #genAI and agents effect// free time