import random
import time

print('Pensando em um número inteiro...')
time.sleep(2)

print('Carregando...')
time.sleep(2)

numero_pensado = random.randint(1, 5)

numero = int(input('Que número estou pensando? '))
print('Você disse o número', numero)

print('A resposta está...')
time.sleep(2)

if numero == numero_pensado:
    print('CORRETA!')
else:
    print('Que pena, você não acertou :(')
    print('Eu pensei no número', numero_pensado)
