#Recebendo as informações necessárias
print('[1] São Paulo')
print('[2] Rio de Janeiro')
print('[3] Bahia')
print('[4] Minas Gerais')
print('[5] Paraná')
codEstado = int(input('Qual o código do estado de origem da carga: '))
pesoTon = float(input('Qual o peso da carga em toneladas: '))
codCarga = int(input('Qual o código da carga: '))

#Calculando o peso da carga em Kg e calculando o preço da carga
pesoKg = pesoTon * 1000
precoCarga = 0.0
if codCarga >= 10 and codCarga <= 20:
    precoCarga = pesoKg * 100
elif codCarga >= 21 and codCarga <= 30:
    precoCarga = pesoKg * 250
elif codCarga >= 31 and codCarga <= 40:
    precoCarga = pesoKg * 340

#Calculando o preço do imposto da carga
precoImposto = 0.0
if codEstado == 1:
    precoImposto = precoCarga * 35/100
elif codEstado == 2:
    precoImposto = precoCarga * 25/100
elif codEstado == 3:
    precoImposto = precoCarga * 15/100
elif codEstado == 4:
    precoImposto = precoCarga * 5/100
elif codEstado == 5:
    precoImposto = 0

#Calculando valor total da carga (Valor da carga + Valor do imposto)
precoFinal = precoImposto + precoCarga

#Printando tudo
print(f'\nPeso do caminhão em Kg: {pesoKg:.2f} Kg')
print(f'Preço da carga: R${precoCarga:.2f}')
print(f'Valor total de Imposto: R${precoImposto:.2f}')
print(f'Valor total de Carga: R${precoFinal:.2f}')

