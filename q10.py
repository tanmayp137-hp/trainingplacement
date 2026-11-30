try:
    num = int(input("enter any num: "))
    100/num
    print("The result is:", result)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
#value error
except ValueError:
    print("Error: Please enter a valid number.")
    # name error
except NameError:
    print("Variable is not declared")