def greet_programmer():
    print("Hello, programmer!")


def greet(name):
    print(f"Hello, {name}!")


def greet_with_default(name="programmer"):
    print(f"Hello, {name}!")


def add(num1, num2):
    return num1 + num2


def halve(number):
    return number / 2


if __name__ == "__main__":
    greet_programmer()            
    greet("Angela")                
    greet_with_default()           
    greet_with_default("Engineer") 
    print(add(4, 6))               
    print(halve(10))