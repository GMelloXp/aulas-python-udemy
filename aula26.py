

"""
formatação de strings com f strings

s - string
d - int
f - float
.<numero de dígitos>f
x ou X - hexadecimal
(caractere)(><^)(quantidade)
> - esquerda
< - direita
^ - centro
Sinal - + ou -
= - força o número a aparecer antes dos zeros
Ex.: 0>100,.1f
conversion flags - !r !s !a

"""

variavel = "ABC"
print(f'{variavel}')
print(f'{variavel: >10}')
print(f'{variavel: <10}.')
print(f'{variavel: ^10}.')
print(f'{1000.5456465465465:0=+10,.1f}')
print(f'O hexadecimal de 1450 é {1450: 08X}')
