def addition(num1, num2):
    result = num1 + num2
    return result


def subtraction(num1, num2):
    result = num1 - num2
    return result


def multiply(num1, num2):
    result = num1 * num2
    return result


def division(num1, num2):
    result = num1 / num2
    return result

    
def format_number(num):
    if isinstance(num, float) and num.is_integer():
        num = int(num)
    return num

def get_number(prompt: str):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Enter the numeric value")

def get_data():
    num1 = get_number("Enter 1st number:")
    num2 = get_number("Enter 2nd number:")
    return num1, num2
   

def main():
    while True:
        print("----------MENU------------")
        print("\n 1.Addition \n 2.Subtraction \n 3.Multiply \n 4.Division \n 5.exit")
        option = input("Enter the operation number:")
        if option == "5":
            break
        if option in ("1", "2", "3", "4"):
            num1, num2 = get_data()
        else:
            print("Invalid operation input")
            continue

        match option:
            case "1":
                op = "+"
                result =  addition(num1, num2)
            case "2":
                op = "-"
                result = subtraction(num1, num2)
            case "3":
                op = "*"
                result = multiply(num1, num2)
            case "4":
                op = "/"
                try:
                    result = division(num1, num2)
                except ZeroDivisionError:
                    print("cannot be divided by zero")
                    continue 

        num1 = format_number(num1)
        num2 = format_number(num2)
        result = format_number(result)
        print(f"Result: {num1} {op} {num2} = {result}")

if __name__ == "__main__":
    main()