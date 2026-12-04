print("Press 1 for Espresso")
print("Press 2 for Cappuccino")
print("Press 3 for Cold Coffee")
print("Press 4 for Sandwich")
print("Press 5 for Brownie")
print("Press 6 for Tea")
print("Press 7 for Croissant")
print("Press 8 to exit and for your Total Bill")

product_price = {
    "espresso": 120,
    "cappuccino": 160,
    "cold_coffee": 180,
    "sandwich": 140,
    "brownie": 110,
    "tea": 50,
    "croissant": 150
}

product_stock = {
    "espresso": 20,
    "cappuccino": 15,
    "cold_coffee": 18,
    "sandwich": 12,
    "brownie": 10,
    "tea": 25,
    "croissant": 8
}

print("\nProduct price are =", product_price)
print("\nAvailable stocks for the products are =", product_stock)

total_bill = 0

while True:
    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        print("Espresso is selected")
        no_packets = int(input("Enter the quantity to order: "))
        if no_packets <= product_stock["espresso"]:
            bill = no_packets * product_price["espresso"]
            print("Bill for the espresso is =", bill)
            product_stock["espresso"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient stock")

    elif choice == 2:
        print("Cappuccino is selected")
        no_packets = int(input("Enter the quantity to order: "))
        if no_packets <= product_stock["cappuccino"]:
            bill = no_packets * product_price["cappuccino"]
            print("Bill for the cappuccino is =", bill)
            product_stock["cappuccino"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient stock")

    elif choice == 3:
        print("Cold Coffee is selected")
        no_packets = int(input("Enter the quantity to order: "))
        if no_packets <= product_stock["cold_coffee"]:
            bill = no_packets * product_price["cold_coffee"]
            print("Bill for the cold coffee is =", bill)
            product_stock["cold_coffee"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient stock")

    elif choice == 4:
        print("Sandwich is selected")
        no_packets = int(input("Enter the quantity to order: "))
        if no_packets <= product_stock["sandwich"]:
            bill = no_packets * product_price["sandwich"]
            print("Bill for the sandwich is =", bill)
            product_stock["sandwich"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient stock")

    elif choice == 5:
        print("Brownie is selected")
        no_packets = int(input("Enter the quantity to order: "))
        if no_packets <= product_stock["brownie"]:
            bill = no_packets * product_price["brownie"]
            print("Bill for the brownie is =", bill)
            product_stock["brownie"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient stock")

    elif choice == 6:
        print("Tea is selected")
        no_packets = int(input("Enter the quantity to order: "))
        if no_packets <= product_stock["tea"]:
            bill = no_packets * product_price["tea"]
            print("Bill for the tea is =", bill)
            product_stock["tea"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient stock")

    elif choice == 7:
        print("Croissant is selected")
        no_packets = int(input("Enter the quantity to order: "))
        if no_packets <= product_stock["croissant"]:
            bill = no_packets * product_price["croissant"]
            print("Bill for the croissant is =", bill)
            product_stock["croissant"] -= no_packets
            print("Stock has been updated =", product_stock)
            total_bill += bill
        else:
            print("Insufficient stock")

    elif choice == 8:
        print("Your Total Bill is =", total_bill)
        print("Thanks for your purchase! Enjoy your cafe visit :)")
        break

    else:
        print("Invalid choice. Please choose a valid option.")