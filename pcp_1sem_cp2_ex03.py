#Recebendo as notas e identificando a menor nota de CP
CP1 = float(input('Informe sua nota da CP1: '))
menorCP = CP1
CP2 = float(input('Informe sua nota da CP2: '))
if CP2 < menorCP:
    menorCP = CP2
CP3 = float(input('Informe sua nota da CP3: '))
if CP3 < menorCP:
    menorCP = CP3
SP1 = float(input('Informe sua nota da SP1: '))
SP2 = float(input('Informe sua nota da SP2: '))
GS = float(input('Informe sua nota da GS: '))

#Média com peso e sem peso
mediaComPeso = (CP1 + CP2 + CP3 - menorCP + SP1 + SP2) / 4 * 0.4 + GS * 0.6
mediaSemPeso = (CP1 + CP2 + CP3 - menorCP + SP1 + SP2 + GS) / 5

#Printando as médias
print(f'Média com peso: {mediaComPeso:.1f}')
print(f'Média sem peso: {mediaSemPeso:.1f}')

