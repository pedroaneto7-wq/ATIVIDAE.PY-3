import os

os.system ('cls')

idade = int(input('digite sua idade: '))

if idade <=16:
    print('não podem votar ')
elif idade <= 17:
    print('voto opicional ')
elif idade <= 65:
    print('voto obrigatorio ')

else:
    print('não é obrigado a votar ')


