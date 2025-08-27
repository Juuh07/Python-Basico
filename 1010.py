#Cálculo simples
codigo1, num1, valor1 = input().split(" ")
codigo2, num2, valor2 = input().split(" ")

valor = (int(num1) * float(valor1)) + (int(num2) * float(valor2))
print(f'VALOR A PAGAR: R$ {valor:.2f}')