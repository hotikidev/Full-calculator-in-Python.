# hello i want to create a calculator !! in python.

print("1.plus")
print("2.less")
print("3.divide")

choice = input("enter you choice : ")

if choice == '1':
    num1 = int(input("Enter num1: "))
    num2 = int(input("Enter num2: "))

    total = num1 + num2
    print(f"RESULT = {total}")


elif choice == '2':
    num1 = int(input("Enter num1: "))
    num2 = int(input("Enter num2: "))

    total = num1 - num2 
    print(f"RESULT = {total}")

elif choice == '3' :
    num1 = int(input("Enter num1: "))
    num2 = int(input("Enter num2: "))

    
    total = num1 * num2 

    print(f"RESULT = {total}")


