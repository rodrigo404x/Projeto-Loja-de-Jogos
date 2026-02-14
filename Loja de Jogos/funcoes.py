def listar_jogos(jogos):
    for jogo in jogos:
        print(f'Nome: {jogo["nome"]}, Preço: R${jogo["preco"]:.2f}, Estoque: {jogo["estoque"]}')

def adicionar_jogo(jogos, nome, preco, estoque):
    novo_jogo = {'nome': nome, 'preco': preco, 'estoque': estoque}
    jogos.append(novo_jogo)
    print(f'Jogo {nome} adicionado com sucesso!')

def vender_jogo(jogos, nome):
    for jogo in jogos:
        if jogo['nome'] == nome:
            if jogo['estoque'] > 0: 
                jogo['estoque'] -= 1
                print(f'Venda realizada: 1 unidade de {nome}. Estoque restante: {jogo["estoque"]}')
            else:
                print(f'Estoque insuficiente para {nome}.')
            return
    print(f'Jogo {nome} não encontrado.')
