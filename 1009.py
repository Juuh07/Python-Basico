#salário com bônus
nome = (input())
salario = float(input())
vendas = float(input())

total = (vendas*0.15) + salario
print(f'TOTAL = R$ {total:.2f}')