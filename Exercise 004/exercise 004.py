#Declaration of variables
avalia_info = input('Insira uma informação para analisar: ')

print(f'O tipo primitivo de [{avalia_info}] é {type(avalia_info)}.') #Imprimindo o tipo primitivo

#Aninhando avaliações do input e imprimindo resultado. Embora seja mais prático e profissional modularizar essas avaliações e evitar o 'cópia e cola', não é objetivo desse exercício, modularização é tema de outra atividade.
if avalia_info == '':
    print(f'O resultado -> [{avalia_info}] <- capturado pelo teclado está vazio, nenhum caractere foi digitado.')
else:
    if avalia_info.isspace():
        print(f'O item-> [{avalia_info}] <- possui apenas espaços inseridos.')
    elif avalia_info.isnumeric():
        print(f'O item -> [{avalia_info}] <- e é totalmente numérico.')
    else:
        if avalia_info.isalpha():
            print(f'O item -> [{avalia_info}] <- é alfabético.')
            if avalia_info.istitle():
                print(f'O item -> [{avalia_info}] <- está com formatado como título.')
            else:
                print(f'O item -> [{avalia_info}] <- está não está formatado como título.')
                if avalia_info.isupper():
                    print(f'O item -> [{avalia_info}] <- está em maiúsculas.')
                elif avalia_info.islower():
                    print(f'O item -> [{avalia_info}] <- está em minusculas.')
        elif avalia_info.isalnum():
            print(f'O item -> [{avalia_info}] <- é alfanumérico.')
            if avalia_info.istitle():
                print(f'O item -> [{avalia_info}] <- está com formatado como título.')
            else:
                print(f'O item -> [{avalia_info}] <- está não está formatado como título.') 
                if avalia_info.isupper():
                    print(f'O item -> [{avalia_info}] <- está em maiúsculas.') 
                elif avalia_info.islower():
                    print(f'O item -> [{avalia_info}] <- está em minusculas.')
                else:
                    print(f'O item -> [{avalia_info}] <- não pôde ser avaliado além deste ponto...')
