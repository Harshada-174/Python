#  user-defined exception class
class NegativeNumberError(Exception):
    """Exception raised when a negative number is entered."""
    pass

#  check number 
def check_number(num):
    if num < 0:
        print("Error: Negative number entered! Please enter a positive number.")
    else:
        print("You entered:", num)


try:
    number = int(input("Enter a positive number: "))
    check_number(number)
except ValueError:
    print("Invalid input! Please enter a number.")
else:
    print("No exception occurred.")
finally:
    print("Program execution completed.")




