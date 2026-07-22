# Python Functions Assignment

# Q1: Function to print the length of a list
def print_list_length(my_list):
    print("Length of the list is:", len(my_list))


# Q2: Function to print all elements of a list in a single line
def print_list_elements(my_list):
    print("List elements are:")
    for item in my_list:
        print(item, end=" ")
    print()   # Move to the next line


# Q3: Function to find the factorial of a number
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result = result * i

    print("Factorial of", n, "is:", result)


# Q4: Function to convert PKR into USD
def convert_pkr_to_usd(pkr):
    exchange_rate = 280  # Example: 1 USD = 280 PKR
    usd = pkr / exchange_rate
    print("USD =", round(usd, 2))


# Q5: Function to check whether a number is even or odd
def check_even_odd(number):
    if number % 2 == 0:
        print(number, "is Even")
    else:
        print(number, "is Odd")