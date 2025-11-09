# Contador de Cliques em um Botão (Simulado)
# Simule um contador que pergunte quantas vezes o botão foi clicado e
#  mostre mensagens como “Clique 1 registrado”, “Clique 2 registrado” até o número informado.

clique = int(input('Digite o valor desejado de cliques: '))
for i in range(clique):
    print(f'clique número {i}/{clique} registrado')