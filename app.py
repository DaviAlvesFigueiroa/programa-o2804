# for

# laco de for, ele é finito: quando eu sei o número de repetições
#lista_frutas = ['melancia', 'abacaxi', 'melão', 'pera']
#fruta = 'melancia'

#for f in fruta:
 # print(f)

#for range(inicio, fim, salto )

#for _ in range(1,20,2):
#    print("Repeti")

lista_nomes = ['Arthur Cintra de Sousa', 'Arthur Duarte Tanaka','Arthur Ribeiro de Oliveira','Artur Faleiros Martins','Davi Alves Figueiroa']

for i, nome in enumerate(lista_nomes):
   print(f'{i+1}° {nome}')


nome_buscar = input("Digite um nome para buscar: ").title()

if'Arthur Duarte Tanaka' in lista_nomes:
  print('Usuário encontrado!')