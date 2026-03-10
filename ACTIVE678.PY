choice = input("1: Decimal to Binary\n2: Binary to Decimal\nChoose: ")

if choice == "1":
    dec = input("Enter decimal: ")
    if dec.isdigit():
        print("Binary:", bin(int(dec))[2:])
    else:
        print("Invalid decimal!")

elif choice == "2":
    b = input("Enter binary: ")
    if all(ch in "01" for ch in b):
        print("Decimal:", int(b, 2))
    else:
        print("Invalid binary!")

else:
    print("Invalid choice!")