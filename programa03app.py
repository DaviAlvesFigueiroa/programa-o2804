"""
sistema: calculadora
"""
while True:
    print(30*"-", "Calculadora", 30*"-" )
    num1 = int(input('Digite um número: '))
    num2 = int(input('Digite o segundo número: '))
    print('1 - soma')
    print('2 - subtração')
    print('3 - multiplicação')
    print('4 - divisão')
    print('5 - sair')
    opcao = input('Digite a operação (+,-,*,/): ') 

    match opcao:
        case '1':    
         resultado = num1 + num2
         print(f'{num1} + {num2} = {resultado}')
         pass
        case '2':
             resultado = num1 - num2
             print(f'{num1} - {num2} = {resultado}')
             pass
        case '4':
             resultado = num1 / num2
             print(f'{num1} / {num2} = {resultado}')
             pass
        case '3':
             resultado = num1 * num2
             print(f'{num1} * {num2} = {resultado}')
             pass