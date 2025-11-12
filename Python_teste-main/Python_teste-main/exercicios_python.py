#Exercício 1#
for i in range(1,6):
    if i % 2 == 0:
        print ("par ", i)
    else:
        print("impar ", i)
print('')

#Exercício 2#
numero = int(input("Digite seu número: "))
print('')
print('Aqui está a tabuada de', numero, 'é: ')
print('')
i = 1

while i <= 10:
    print(numero, 'x', i, '=', numero*i)
    i += 1

print('')