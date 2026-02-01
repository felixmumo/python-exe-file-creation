#sum of two users input numbers
def sum_two_numbers(num1, num2):
    return num1 + num2  

#Example usage
if __name__ == "__main__":
    number1 = float(input("Enter first number: "))
    number2 = float(input("Enter second number: "))
    result = sum_two_numbers(number1, number2)
    print(f"The sum of {number1} and {number2} is {result}")
        