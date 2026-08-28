import os

os.system ('cls')

p1 =int(input('digite um numero: '))
s2 =int(input('digite um numero: '))

maior = max(p1,s2)
menor = min(p1,s2)

print(f'p1 ', {p1})
print(f's2 ', {s2})
print(f'maior   {maior}')
print(f'menor  {menor}')