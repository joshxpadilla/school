def display_menu():
    print("--- Calculator ---")
    print("[1] Addition")
    print("[2] Subtraction")
    print("[3] Multiplication")
    print("[4] Division")
    print("[0] Exit")
    print("------------------")

def get_choice() -> str:
    display_menu()
    choice = input("Enter choice: ")
    return choice

def get_nums():
    while True:
        try:
            num1 = int(input("Enter first number: "))
            num2 = int(input("Enter second number: "))
            return num1, num2
        except:
            print("Invalid input! Please input number.")

def display(v) -> None:
    print(f"Result: {v}")

def add(x, y) -> int:
    return x + y
def sub(x, y) -> int:
    return x - y
def mul(x, y) -> int:
    return x * y
def div(x, y) -> int | None:
    if x == 0:
        print("Division Error: You can't divide zero!")
        return
    return x / y

def main():
    while True:
        choice = get_choice()
        match choice:
            case "1":
                num1, num2 = get_nums()
                result = add(num1, num2)
                display(result)
            case "2":
                num1, num2 = get_nums()
                result = sub(num1, num2)
                display(result)
            case "3":
                num1, num2 = get_nums()
                result = mul(num1, num2)
                display(result)
            case "4":
                num1, num2 = get_nums()
                result = div(num1, num2)
                display(result)
            case "0":
                print("Exit...")
                break
            case _:
                print("Invalid input!")
main()
