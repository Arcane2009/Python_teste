idade = 20

if idade > 18:
    print("Voce e maior de idade")
    print("Bloco 1")
else:
    print("Voce e menor de idade")
    print("Bloco 2")

for i in range(0,11):
    print(i)

contador = 1
while contador <=10:
    print(contador)
    contador +=1

#______________________________________#

def calcula_IMC(peso, altura):
    return peso/(altura*altura)

def classificar_IMC(imc):
    if imc < 18.5:
        return 'Abaixo do peso'
    elif imc < 24.9:
        return 'Peso normal'
    elif imc < 29.9:
        return 'Sobrepeso'
    elif imc < 34.9:
        return 'Obesidade I'
    elif imc < 39.9:
        return 'Obesidade II'
    else:
        return 'Obesidade III'
    
peso = 70
altura = 1.70
imc = calcula_IMC(peso, altura)
classificacao_IMC = classificar_IMC(imc)

print('IMC: ', imc)
print('Classificacao do seu IMC: ', classificacao_IMC)

