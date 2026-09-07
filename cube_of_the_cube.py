def cube(number):
    return number * number * number

# Define a function which will execute a cube function if the user's entered number is divisible by 3
def by_three(number):
    if number  % 3 == 0:
        return cube(number)
    else:
        return False

# Displaying Result
print(by_three(9))
print(by_three(4))