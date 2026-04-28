'''
Turma: 2 DS

programa de sorteio 2

'''


import random
import time
import os
lista_nomes = []
lista_sorteados = []
print(30*"-", "Bem Vindo O sistema de sorteios", 30*"-")
while True:
    nome = input("Digite um nome para ser sorteado: ").title()
    lista_nomes.append(nome)
    opcao = input("Deseja adicionar mais? (s - Sim) ou enter para parar!").lower()
    if opcao != "s":
        break
    
while True:
    if not lista_nomes:
        print('A lista de nomes está vazia')
        break
    else:
        nome_sorteado = random.choice(lista_nomes)
        lista_nomes.remove(nome_sorteado)
        lista_sorteados.append(nome_sorteado)
        os.system('cls')

    for i in range(5,0,-1): 
        time.sleep(1)
        os.system('cls')
        print(f'contagem refressiva...{i}')

    print(f'O sorteado foi: {nome_sorteado}')
    sortear_novamente = input("Deseja sortear outro nome? (s - sim)").lower()

    if sortear_novamente == 'n':
       break
       
print(lista_sorteados)       
print('Fim do programa!')