
"""
introdução ao try/except

try -> tentar executar o código
except -> ocorreu algum erro ao tentar executar


"""

#exemplo

# numero_str = input('Digite um número e irei dobra-lo: ')


# if numero_str.isdigit():
#   numero_float = float(numero_str)
#   print(f"O dobro de {numero_str} é {numero_float * 2:.2f}")
# else:
#   print("Isso n é um número")


#exemplo usando o try/except

numero_str = input('Digite um número e irei dobra-lo: ')

try:
    numero_float = float(numero_str)
    print("Float", numero_float)
    print(f"O dobro de {numero_str} é {numero_float * 2:.2f}")
except:
    print("Isso n é um número")
