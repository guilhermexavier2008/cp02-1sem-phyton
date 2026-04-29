#Recebendo os dados necessários
nome = input('Digite seu nome: ')
idade = int(input('Digite sua idade: '))
rendaMensal = float(input('Digite sua renda mensal: '))
valorEmprestimo = float(input('Digite o valor desejado do empréstimo: '))
qntParcelas = int(input('Digite a quantidade de parcelas: (3 até 24) '))

#Função para definir aprovamento do empréstimo
def aprovamento(anos, emprestimo, rendaM):
    if anos >= 18 and emprestimo <= 20 * rendaM:
        Aprovado = 1
        return Aprovado

#Função para definição da taxa de juros ao mês
def taxaJuros(parcelas):
    if parcelas <= 6:
        juros = 0.05
    elif parcelas > 6 and parcelas <= 12:
        juros = 0.08
    elif parcelas > 12 and parcelas <= 24:
        juros = 0.1
    return juros

#Função para definir o valor da parcela mensal
def parcelasFixas(emprestimo, parcelasTotais):
    i = taxaJuros(parcelasTotais)
    valorParcela = emprestimo * ((i*(1+i)**parcelasTotais)/((1+i)**parcelasTotais-1))
    return valorParcela

#Função para saber o total pago
def totalPago(parcelas, Valorparcelas):
    total = Valorparcelas * parcelas
    return total

#Função para saber o total de juros pago
def totalJurosPago(Valorparcelas, parcelas, emprestimo):
    totalpago = totalPago(parcelas, Valorparcelas)
    juros = totalpago - emprestimo
    return juros

#Realizando todos os cálculos
Aprovado = aprovamento(idade, valorEmprestimo, rendaMensal)
jurosMensal = taxaJuros(qntParcelas)
parcelaMensal = parcelasFixas(valorEmprestimo, qntParcelas)
total = totalPago(qntParcelas, parcelaMensal)
totalJuros = totalJurosPago(parcelaMensal, qntParcelas, valorEmprestimo)

#Printando tudo
if Aprovado == 1:
    print(f'\nVOCÊ FOI APROVADO {nome.upper()}!')
    print(f'TAXA DE JUROS MENSAL: {jurosMensal*100}%')
    print(f'VALOR DA PARCELA MENSAL: R${parcelaMensal:.2f}')
    print(f'TOTAL A SER PAGO: R${total:.2f}')
    print(f'TOTAL DE JUROS A SER PAGO: R${totalJuros:.2f}')
else:
    print(f'VOCÊ NÃO FOI APROVADO {nome.upper()}!')