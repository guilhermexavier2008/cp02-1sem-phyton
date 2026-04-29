#Recebendo as informações necessárias
nome = input('Qual seu nome: ')
print('1 - Gerente')
print('2 - Analista')
print('3 - Assistente')
print('4 - Estagiário')
cargo = int(input('Qual seu cargo: '))
salario = float(input('Qual seu salário: '))
horasExtras = float(input('Quantas horas extras trabalhou: '))
faltas = int(input('Quantas vezes faltou: '))
bonusSouN = input('Recebeu bônus? (s/n) ')

#Função de cáculo de horas extras
def calcular_horasExtras(salarioBase, horasMais):
    valorHE = horasMais * (1.5/100 * salarioBase)
    return valorHE

#Função de cáculo de desconto de faltas
def calcular_descontoFaltas(salarioBase, faltasTotais):
    descontoFaltas = faltasTotais * (2/100 * salarioBase)
    return descontoFaltas

#Função bônus
def bonus(temBonus, cargoAtual):
    if temBonus.strip().lower() in 'Ss' and cargoAtual == 1:
        totalBonus = 1000
    elif temBonus.strip().lower() in 'Ss' and cargoAtual == 2:
        totalBonus = 500
    elif temBonus.strip().lower() in 'Ss' and cargoAtual == 3:
        totalBonus = 300
    elif temBonus.strip().lower() in 'Ss' and cargoAtual == 4:
        totalBonus = 100
    return totalBonus

#Chamando as funções
ValorHorasExtras = calcular_horasExtras(salario, horasExtras)
ValorDescontoFaltas = calcular_descontoFaltas(salario, faltas)
ValorBonus = bonus(bonusSouN, cargo)

#Calculando o necessário
SalarioBruto = salario + ValorBonus + ValorHorasExtras
TotalAcrescimos = ValorBonus + ValorHorasExtras
TotalDescontos = ValorDescontoFaltas
SalarioTotal = SalarioBruto - TotalDescontos

#Printando tudo
print(f'\nSenhor(a) {nome}, aqui está a relação do seu salário')
print(f'SALÁRIO BRUTO: R${SalarioBruto:.2f}')
print(f'TOTAL ACRÉSCIMOS: R${TotalAcrescimos:.2f}')
print(f'TOTAL DESCONTOS: {TotalDescontos:.2f}')
print(f'SALÁRIO LÍQUIDO: {SalarioTotal:.2f}')