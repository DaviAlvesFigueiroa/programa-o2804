'''
Programa 01 

Prof: Karython Gomes
Turma 2 Desenvolvimento de sistemas

Sistemas de sorteio 1.0
'''
import os
import random


lista_nomes = ['Arthur Cintra de Sousa', 'Arthur Duarte Tanaka','Arthur Ribeiro de Oliveira','Artur Faleiros Martins','Davi Alves Figueiroa']

nome_sorteado = random.choice(lista_nomes)


lista_sorteados = []
sorteados = 0
while sorteados < 5:
     nome_sorteado = random.choice(lista_nomes)
     print(f'Sorteado: {nome_sorteado}')
     lista_sorteados.append(nome_sorteado)
    print(f'Lista de Sorteados {len(lista_nomes)}')
lista_nomes.remove(nome_sorteado)
    print(f'Lista atualizada {len(lista_nomes)}')
    sorteados +=1

 print('Fim do Programa!')