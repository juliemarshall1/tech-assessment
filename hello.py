# Ask user for thier name
def hello(to="world"):
    print("Hello,", to)
name = input("What is your name? ").strip().title()
hello()
# Say Hello to user
print(f"Hello, {name}")
