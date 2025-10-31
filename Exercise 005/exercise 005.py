valor = ''
while valor == '': #While loop com tratamento de Try Except garantirá que a minha entrada de dados venha com tipo correto e o programa não irá encerrar subtamente caso o usuário não colabore.
    try: 
        valor = int(input('Insira um número para exibir o sucessor e o ancecessor: ').strip())
    except:
        print('Entrada de dados está incorreta, tente um número [0,1,2,3,4,5,6,7,9]... \n')
        valor = ''

print(f'O número inserido [{valor}] possui como seu sucessor [{valor + 1}] [{valor - 1}]')
