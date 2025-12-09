# # Informações sobre o filme
# name = input("Digite o nome do filme:\n")
# yearRelease = int(input("Digite o ano do filme:\n"))
# rating = float(input("Digite a avaliação do filme (0.0 a 10.0):\n"))

# # Verificar se o filme é recomendado 
# if rating > 8.0 and yearRelease >= 2010:
#     print(f"O filme '{name}' é recomendado.")   
# else:
#     print(f"O filme '{name}' não é recomendado.")

num1 = float(input("Digite o primeiro número:\n"))
num2 = float(input("Digite o segundo número:\n"))
operation = input("Digite a operação (+ - * /):\n")

if operation == "+":
    result = num1 + num2   
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        print("Erro: Divisão por zero.")
        result = 0

else:
    print("Operação inválida.")
    result = 0
print(f"O resultado da operação é: {result:.2f}")


    

