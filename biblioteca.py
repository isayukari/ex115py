def leiaInt(msg):
    while True:
        try:
            n = int(input(msg))
        except (ValueError, TypeError):
            print('ERRO:digite um numero valido')
            continue
        except (KeyboardInterrupt):
            print('o usuario saiu')
        else:
            return n

def linha(tam=42):
    return ('-'*tam)

def cabeçalho(txt):
    print(linha())
    print(txt)
    print(linha())

def menu(lista):
    cabeçalho('Menu principal')
    c = 1
    for item in lista:
        print(f'{c}. {item}')
        c+=1
    print(linha())
    opc = leiaInt('Sua opção:')
    return opc