
#função input

# nome = input("Qual é o seu nome? ")
# print(f"Seu nome é {nome}")

#a função input sempre retorna um str

numero1 = input("Digite um número: ")
numero2 = input("Digite outro número: ")

int_numero1 = int(numero1)
int_numero2 = int(numero2)

print(f"A soma dos números é: {int_numero1 + int_numero2}")

#colocamos o valor do input em outra variável para poder transforma-lo em
#um tipo de dado numérico para que não haja erro e quebre o código.
