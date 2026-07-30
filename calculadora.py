print('Calculadora')
n1 = int(input('\033[1:31mDigite o número\033[m: '))
n2 = int(input('\033[1:31mDigite outro número\033[m: '))
s =input('\033[1:33mEscolha  sinal\033[m \n +  \n -  \n /  \n *  \n  ')

if s == '+':
    res = n1 + n2
    print(f' = \033[1:32m{res}\033[m')
elif s == '-':
    res = n1 - n2
    print(f' = \033[1:32m{res}\033[m')
elif s == '/':
    if n2 == 0:
        print('\033[1:31mErro: Não é possível dividir por zero!\033[m')
    else:
        res = n1 / n2
        print(f' = \033[1:32m{res:.2f}\033[m')
elif s == '*':
    res = n1 * n2
    print(f' = \033[1:32m{res}\033[m')
else:
    print('\033[1:31mOpção invalida\033[m')
