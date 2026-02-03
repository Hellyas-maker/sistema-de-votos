from time import sleep
votos = {}


def votação():
    """
    -> Computação dos votos
    :return: Sem Retorno
    """
    while True:
        print('-' * 30)
        print('''Por favor. Registre seu voto:
        Escolha de 1 a 5, ou 0 para sair''')
        op = int(input('Qual o seu voto? '))
        print('-' * 30)

        if op == 0:
            break

        if 1 <= op <= 5:
            votos[op] = votos.get(op, 0) + 1
            print('Voto computado com sucesso!')
            sleep(0.5)

        else:
            print('OPÇÃO INVÁLIDA')
            sleep(1)


votação()

total = sum(votos.values())
print(f'Votos computados: {total}')
sleep(0.5)
print('-' * 30)

for k, v in votos.items():
    print(f'Opção {k} recebeu: {v}')
    sleep(0.5)
print('-' * 30)

maior = max(votos, key=votos.get)
print(f'Opção {maior} recebeu o maior números de votos: {votos[maior]}')
print('-' * 30)


