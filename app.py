from biblioteca import*
import json
galera = []
pessoas = {}


while True:
    resposta = menu(['ver pessoas','cadastrar','deletar','atualizar','sair'])
    if resposta == 1:
        print('opção 1')
        galera = json.load(open('pessoas.json', 'r', encoding='utf-8'))
        for pessoa in galera:
            print(f'{pessoa["nome"]} - {pessoa["idade"]}anos')

    elif resposta == 2:
        print('opção 2')
        galera = json.load(open('pessoas.json', 'r', encoding='utf-8'))
        while True:
            pessoas['nome'] = input("Digite seu nome: ")
            pessoas['idade'] = int(input("Digite sua idade: "))
            galera.append(pessoas.copy())

            with open('pessoas.json', 'w', encoding='utf-8') as arq:
                json.dump(galera, arq, indent=4, ensure_ascii=False)

            with open('pessoas.json', 'r', encoding='utf-8') as arq:
                ad_pessoas = json.load(arq)
            while True:
                resp = str(input('Deseja continuar? [S/N]')).strip().upper()[0]
                if resp in 'SN':
                    break
                print('Erro! Responda apenas S ou N')
            if resp == 'N':
                break


    elif resposta == 3:
        print('opção 3')
        n = 0
        galera = json.load(open('pessoas.json', 'r', encoding='utf-8'))
        for pessoa in galera:
            print(f'{n}. {pessoa["nome"]}')
            n += 1

        galera.pop(int(input('digite um numero:')))

        with open('pessoas.json', 'w', encoding='utf-8') as arq:
            json.dump(galera, arq, indent=4, ensure_ascii=False)

        with open('pessoas.json', 'r', encoding='utf-8') as arq:
            ad_pessoas = json.load(arq)

    if resposta == 4:
        c = 0
        galera = json.load(open('pessoas.json', 'r', encoding='utf-8'))
        for pessoa in galera:
            print(f'{c}. {pessoa["nome"]}')
            c += 1
        p = int(input('digite o numero da pessoa que deseja atualizar a idade:'))
        atualizar = galera[p]
        print(atualizar)
        atualizar['idade'] =int(input('digite a idade'))
        print(atualizar)

        with open('pessoas.json', 'w', encoding='utf-8') as arq:
            json.dump(galera, arq, indent=4, ensure_ascii=False)

        with open('pessoas.json', 'r', encoding='utf-8') as arq:
            ad_pessoas = json.load(arq)

    elif resposta == 5:
        print('saindo')
        break
    else:
        print('ERRO, digite uma opção valida!')

 