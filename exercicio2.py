
# Minha resolução

primeiro_valor = input("Digite um valor: ")
segundo_valor = input("Digite outro valor: ")

#condicionais

if primeiro_valor > segundo_valor:
  sentenca = "primeiro_valor = {valor_1} é maior que o segundo_valor = {valor_2}"
  resultado = sentenca.format(
    valor_1 = primeiro_valor, valor_2 = segundo_valor
  )
  print(resultado)
elif segundo_valor > primeiro_valor:
  sentenca = "segundo_valor = {valor_2} é maior que o primeiro_valor = {valor_1} "
  resultado = sentenca.format(
    valor_1 = primeiro_valor, valor_2 = segundo_valor
  )
  print(resultado)
else:
  sentenca = "primeiro_valor = {valor_1} e segundo_valor = {valor_2} são iguais"
  resultado = sentenca.format(
    valor_1 = primeiro_valor, valor_2 = segundo_valor
  )
  print(resultado)

print("Fim!")

# Resolução do professor

# primeiro_valor = input("Digite um valor: ")
# segundo_valor = input("Digite outro valor: ")

# if primeiro_valor >= segundo_valor:
#   print(f"{primeiro_valor=} é maior que {segundo_valor=}")
# else:
#   print(f"{segundo_valor=} é maior que {primeiro_valor=}")
