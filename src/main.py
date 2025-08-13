
def add(x, y):
    return x + y



def subtract(x, y):
    return x - y



def multiply(x, y):
    return x * y



def divide(x, y):
    return x / y


print("Selecione a operação:")
print("1.Somar")
print("2.Subtrair")
print("3.Multiplicar")
print("4.Dividir")

while True:

    choice = input("Escolha um número (1/2/3/4):")


    if choice in ('1', '2', '3', '4'):
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        if choice == '1':
            print(num1, "+", num2, "=", add(num1, num2))

        elif choice == '2':
            print(num1, "-", num2, "=", subtract(num1, num2))

        elif choice == '3':
            print(num1, "*", num2, "=", multiply(num1, num2))

        elif choice == '4':
            print(num1, "/", num2, "=", divide(num1, num2))


        next_calculation = input("Você quer calcular novamente? (sim/não): ")
        if next_calculation == "não":
            break

    else:
        print("invalidação de entrada, por favor escolha uma operação válida.")