# Import de dados e funções
from jogos import jogos 
from funcoes import listar_jogos, adicionar_jogo, vender_jogo

# Loop principal do código
while True:
    print('\n=== Loja de Jogos ===')
    print('1 - Listar jogos')
    print('2 - Adicionar jogo')
    print('3 - Vender jogo')
    print('4 - Sair')
    opcao = input('Escolha uma opção: ')
    
    # Ações do menu principal
    if opcao == '1': 
        listar_jogos(jogos)
    
    elif opcao == '2':
        # Pede os dados do jogo para adicionar
        nome = input('Digite o nome do jogo: ')
        try:
            preco = float(input('Digite o preço do jogo: '))
            estoque = int(input('Digite a quantidade em estoque: '))
            adicionar_jogo(jogos, nome, preco, estoque)
        except ValueError:
            print('Preço ou estoque inválido. Digite números corretos.')
        
    elif opcao == '3':
        # Pede os dados do jogo para vender
        nome = input('Qual jogo será vendido? ')
        vender_jogo(jogos, nome)
        
    elif opcao == '4': 
        print('Saindo do sistema...')
        break
    else:
        print('Opção inválida. Tente novamente.')
