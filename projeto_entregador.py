from datetime import datetime
import json

entregas=[]
despesas=[]

print('='*35)
print('Bem vindo ao seu diario de entregas')
print('='*35)


def salvar_dados():#funcao salvar dados
    dados={'entregas': entregas, # cria um dicionario com os dados
           'despesas': despesas}
    with open('dados.json', 'w') as arquivo: # abrindo ou criando um arquivo chamado dados json
        json.dump(dados, arquivo) #pega o dicionario dados e salva no arquivo

def carregar_dados(): # funcao para carregar os dados
    global entregas, despesas # aqui diz que quer mecher nas variaveis fora da funcao
    try: #tratativa de erro
        with open('dados.json', 'r') as arquivo: # abre o arquivo no modo leitura
            dados = json.load(arquivo) # aqui le o arquivo e trasforma em dicionario python, ao contrario de dump
            entregas = dados['entregas']
            despesas = dados['despesas']
    except FileNotFoundError:# tratativa se os arquivos nao exister cria listas vazias
        entregas = []
        despesas = []

def adicionar_entrega():#funcao para adicionar entrega
    nome = input('Digite o nome do cliente: ')
    endereco = input('Digite o endereço do cliente: ')
    valor = float(input('Digite o valor da entrega: '))
    data = datetime.now().strftime('%d/%m/%Y %H:%M')
    entrega = {'nome': nome, #coloca todas as informacoes em um dicionario
               'endereco': endereco,
               'valor': valor,
               'data': data}
    entregas.append(entrega)#salva o dicionario em uma lista
    salvar_dados() #traz a funcao de salvar no arquivo

def listar_entrega():#funcao para listar as entregas
        if not entregas:# verifica se tem alguma coisa na lista
            print('Nenhuma entrega cadastrada.')
        else:
            for i, e in enumerate(entregas):# usa o for para percorrer a lista e mostra os dados
                print(f"{i} - {e['nome']} | {e['endereco']} | R${e['valor']} | {e['data']}")

def despesa_entrega():# funcao para cadastrar as despesas
    tipo = input('Digite o tipo de despesa: ')
    valor = float(input('Digite o valor da despesa: '))
    data = datetime.now().strftime('%d/%m/%Y %H:%M')
    despesa = {'tipo': tipo, # coloca as informacoes no dicionario
               'valor': valor,
               'data': data}
    despesas.append(despesa)# salva o dicionario em uma lista
    salvar_dados() # traz a funcao de salvar os dados em arquivo

def listar_despesa():#funcao listar as despesas
    if not despesas:#verifica se tem alguma coisa na lista
        print('Nenhuma despesa cadastrada.')
    else:
        for i, e in enumerate(despesas):# usa o for para percorrer a lista e mostrar os dados
            print(f"{i} - {e['tipo']} | R${e['valor']} | {e['data']}")

def total_lucro():#funcao para mostrar o lucro
    total_ganho= sum(e['valor'] for e in entregas)# cria a variavel para salvar os ganhos
    total_despesa= sum(d['valor'] for d in despesas)#cria a variavel para salvar as despesas
    lucro= total_ganho - total_despesa
    print(f'Total ganho: {total_ganho}')
    print(f'Total despesa: {total_despesa}')
    print(f'Total lucro: {lucro}')



carregar_dados()

while True:
    print('1- ADICIONAR ENTREGA')
    print('2- LISTAR ENTREGAS')
    print('3- MOSTRAR VALOR GANHO')
    print('4- ADICIONAR DESPESAS')
    print('5- LISTAR DESPESAS')
    print('6- VER LUCRO')
    print('0- SAIR')

    try:
        opcao = int(input('Digite uma opcao: '))
    except ValueError:
        print('Digite apenas números!')
        continue

    if opcao == 1:
        adicionar_entrega()

    elif opcao == 2:
        listar_entrega()

    elif opcao == 3:
       print( 'Voce ganhou R$',  sum(e['valor'] for e in entregas))

    elif opcao == 4:
        despesa_entrega()

    elif opcao == 5:
        listar_despesa()

    elif opcao == 6:
        total_lucro()


    elif opcao == 0:
        break

    else:
        print('Opcao invalida!')