
"""
fatiamento de strings

012345678

Ola mundo

-987654321

Fatiamento: [i:f:p] [::]

Obs.: a função len retorna a quantidade de
caracteres da string


"""

variavel = "Olá mundo"
print(variavel[1:5]) #isso indica que vai fatiar do índice 1 (início[i] ) até o índice 5 (fim[5]), pq o índice 5 é como se fosse o limitador, então só vai mostrar até o índice 4.

print(len(variavel))
print(variavel[0:9:2]) #isso indica que ele vai mostar os caracteres pulando de 2 em 2
print(variavel[::-1])
