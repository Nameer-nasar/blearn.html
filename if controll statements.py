name = int(input("enter a number"))
if name < 0:
    print("number is negative")
elif name == 0:
    print("number is zero")
else:
    print("number is positve")

    # restaurant menu//

    option = int(input("choose from the menu: 1 for biriyani, 2 for noodles, 3 for chappati, 4 for kabab"))

    if option == 1:
        print("you selected biryani")
    elif option == 2:
        print("you selected noodles")
    elif option == 3:
        print("you selected chapati")
    elif option == 4:
        print("you selected kebab")
    else:
        print("invalid selection")
