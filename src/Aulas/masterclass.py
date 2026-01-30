print('Olá Mundo!')

nome = input('Qual é o seu nome? ')
idade = input('Qual é a sua idade? ')
print(f'Olá, {nome}! Você tem {idade} anos.')

if idade >= '18' and idade <= '75':
    print('Você pode dirigir.')
else:
    print('Você não pode dirigir.')