#função format

a = "AAA"

b = "BBB"

c = 1.2

string = "b={nome2} a={nome1} c={nome3:.2f}"
#string = "b={1} a={0} c={3} também podemos passar os dados dessa forma,
# pois indica o índice, ou seja, a posição de cada argumento"

formato = string.format(
  nome1 = a, nome2 = b, nome3 = c
)

print(formato)

"""
toda função dentro de um objeto é chamado de método
nome1 -> chamamos de parâmetro nomeado
a (o valor de nome1) -> chamamos de argumento

"""
