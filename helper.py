def leiaInt(msg):
    while True:
        try:
            return int(input(msg))
        except (ValueError, TypeError):
            print('ERRO: digite um numero valido')
        except KeyboardInterrupt:
            print('o usuario saiu')

def linha(tam=42):
    return '-' * tam

def cabecalho(txt):
    print(linha())
    print(txt)
    print(linha())

def menu(lista):
    cabecalho('Menu principal')
    for c, item in enumerate(lista, 1):
        print(f'{c}. {item}')
    print(linha())
    opc = leiaInt('Sua opção: ')
    print(linha())
    return opc