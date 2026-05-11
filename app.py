from helper import *
from time import sleep
import json

ARQUIVO = 'pessoas.json'

def carregar():
    try:
        with open(ARQUIVO, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def salvar(galera):
    with open(ARQUIVO, 'w', encoding='utf-8') as f:
        json.dump(galera, f, indent=4, ensure_ascii=False)

def listar(galera):
    if not galera:
        print('Nenhuma pessoa cadastrada.')
        return
    for pessoa in galera:
        print(f'{pessoa["nome"]} - {pessoa["idade"]} anos')

def confirmar(msg='Deseja continuar? [S/N] '):
    while True:
        resp = input(msg).strip().upper()
        if resp in ('S', 'N'):
            return resp == 'S'
        print('Erro! Responda apenas S ou N')


while True:
    resp = menu(['Ver pessoas', 'Cadastrar', 'Deletar', 'Atualizar', 'Sair'])
    galera = carregar()

    match resp:
        case 1:
            print('** Listando usuários **')
            listar(galera)
            sleep(2)
        case 2:
            print('** Cadastrando usuário **')
            while True:
                nome = input('Digite seu nome: ')
                idade = leiaInt('Digite sua idade: ')
                galera.append({'nome': nome, 'idade': idade})
                salvar(galera)
                if not confirmar():
                    break
        case 3:
            print('** Deletando usuário **')
            listar(galera)
            idx = leiaInt('Digite o número: ')
            galera.pop(idx)
            salvar(galera)
        case 4:
            print('** Atualizando usuário **')
            listar(galera)
            idx = leiaInt('Digite o número da pessoa: ')
            galera[idx]['idade'] = leiaInt('Digite a nova idade: ')
            salvar(galera)
        case 5:
            print('Saindo...')
            sleep(1)
            break

        case _:
            print('ERRO: digite uma opção válida!')