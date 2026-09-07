def check_age(age):
    if age > 0:
        if age >= 18:
            return "You are an adult"
        else:
            return "You are a child."
    else:
        return "Invalid Age!"
age = int(input("Enter your age: "))
print(check_age(age))