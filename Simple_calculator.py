def calc(a,b, opt):
    match opt:
        case "+":
            return a+b
        case "-":
            return a-b
        case "*":
            return a*b
        case "/":
            return a/b
        case _:
            return "Invalid operator"
a = int(input("Enter first number: "))
b = int(input("Enter second number: ")) 
opt = input("Enter operator (+, -, *, /): ")
result = calc(a,b,opt)
print(f"The result of {a} {opt} {b} is: {result}")