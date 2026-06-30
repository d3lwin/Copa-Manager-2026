import persistencia
import selecoes
import jogadores
import partidas
import utils

def Main():
    #Carregando arquivos
    lista_jogadores = persistencia.carregar_jogadores(r"d:\Escola\Algoritmos de Programação\Q - Final - Copa Manager 2026\copa_manager\jogadores_salvos.txt")
    lista_partidas = persistencia.carregar_partidas(r"d:\Escola\Algoritmos de Programação\Q - Final - Copa Manager 2026\copa_manager\partidas_salvas.txt")
    lista_selecoes = persistencia.carregar_selecoes(r"d:\Escola\Algoritmos de Programação\Q - Final - Copa Manager 2026\copa_manager\selecoes_salvas.txt")

    #Mostrando menu
    while True:
        #Limpando a tela
        utils.limpar_tela()
        #Exibindo menu
        exibir_menu(lista_jogadores, lista_partidas, lista_selecoes)
        #Pedindo opção do menu
        opcao = utils.ler_inteiro("Escolha uma opção: ")

        #Opções agrupadas por função, não estão numericamente ordenadas.

        #Cadastros
        if opcao == 1: #Cadatro de seleção
            utils.limpar_tela()
            lista_selecoes = selecoes.cadastrar_selecao(lista_selecoes)


        elif opcao == 6: #Cadastro de jogador
            utils.limpar_tela()
            lista_jogadores.append(jogadores.cadastrar_jogador(lista_jogadores, lista_selecoes))


        elif opcao == 10: #Cadastro de partida
            utils.limpar_tela()
            lista_partidas.append(partidas.cadastrar_partida(lista_partidas, lista_selecoes))


        #Listagem/ordenação
        elif opcao == 2: #Listar seleções
            utils.limpar_tela()
            #Verificando ordenação da lista
            filtrar = utils.ler_inteiro("Deseja ordenar a lista?\n (1 - Sim / 0 - Não)\n")

            #Listando de acordo com a ordenação
            if filtrar == 1:
                atributo = selecoes.selecionar_atributo()
                selecoes.listar_selecoes_ordenadas(lista_selecoes, atributo)
            else:
                selecoes.listar_selecoes(lista_selecoes)


        elif opcao == 7: #Listar jogadores
            utils.limpar_tela()
            #Verificando ordenação da lista
            filtrar = utils.ler_inteiro("Deseja ordenar a lista?\n (1 - Sim / 0 - Não)\n")

            if filtrar == 1:
                atributo = jogadores.selecionar_atributo()
                jogadores.listar_jogadores_ordenados(lista_jogadores, lista_selecoes, atributo)
            else:
                jogadores.listar_jogadores(lista_jogadores, lista_selecoes)


        elif opcao == 11: #Listar partidas
            utils.limpar_tela()
            filtrar = utils.ler_inteiro("Deseja ordenar a lista?\n (1 - Sim / 0 - Não)\n")

            #Listando de acordo com a ordenação
            if filtrar == 1:
                atributo = partidas.selecionar_atributo()
                partidas.listar_partidas_ordenadas(lista_partidas, lista_selecoes, atributo)
            else:
                partidas.listar_partidas(lista_partidas, lista_selecoes)


        #Busca
        elif opcao == 3: #Buscar seleção por nome
            utils.limpar_tela()
            selecoes.buscar_selecao_nome(lista_selecoes)


        elif opcao == 8: #Buscar jogador por nome
            utils.limpar_tela()
            jogadores.buscar_jogador_nome(lista_jogadores, lista_selecoes)


        #Filtros
        elif opcao == 4: #Filtrar seleção por grupo/confederação
            utils.limpar_tela()
            #Escolhendo o atributo a ser filtrado
            atributo = selecoes.selecionar_atributo()
            filtro = input("Insira o filtro: ")
            selecoes.listar_selecoes_filtradas(lista_selecoes, atributo, filtro)


        elif opcao == 6: #Mostrar estatísticas
            utils.limpar_tela()
            #Escolhendo a seleção e mostrando estatísticas
            selecao = selecoes.escolher_selecao(lista_selecoes)
            utils.mostrar_estatisticas(lista_jogadores, lista_selecoes, selecao)


        elif opcao == 9: #Filtrar jogadores
            utils.limpar_tela()
            #Escolhendo o atributo a ser filtrado
            atributo = jogadores.selecionar_atributo()
            filtro = input("Insira o filtro: ")
            jogadores.listar_jogadores_filtrados(lista_jogadores, lista_selecoes, atributo, filtro)


        elif opcao == 12: #Exibir tabela de classificação
            utils.limpar_tela()
            #Exibindo tabela de classificação
            partidas.exibir_tabela_classificacao(lista_partidas, lista_selecoes)


        #Saída/salvamento
        elif opcao == 15: #Salva dados
            #Salvando dados
            persistencia.salvar_jogador(r"d:\Escola\Algoritmos de Programação\Q - Final - Copa Manager 2026\copa_manager\jogadores_salvos.txt", lista_jogadores)
            persistencia.salvar_partidas(r"d:\Escola\Algoritmos de Programação\Q - Final - Copa Manager 2026\copa_manager\partidas_salvas.txt", lista_partidas)
            persistencia.salvar_selecoes(r"d:\Escola\Algoritmos de Programação\Q - Final - Copa Manager 2026\copa_manager\selecoes_salvas.txt", lista_selecoes)
            input("Dados salvos com sucesso!")


        elif opcao == 0: #Salva dados e fecha
            #Salvando dados
            persistencia.salvar_jogador(r"d:\Escola\Algoritmos de Programação\Q - Final - Copa Manager 2026\copa_manager\jogadores_salvos.txt", lista_jogadores)
            persistencia.salvar_partidas(r"d:\Escola\Algoritmos de Programação\Q - Final - Copa Manager 2026\copa_manager\partidas_salvas.txt", lista_partidas)
            persistencia.salvar_selecoes(r"d:\Escola\Algoritmos de Programação\Q - Final - Copa Manager 2026\copa_manager\selecoes_salvas.txt", lista_selecoes)
            input("Dados salvos com sucesso!")
            #Finalizando o programa
            utils.limpar_tela()
            break
        


def exibir_menu(jogadores, partidas, selecoes):
    #Exibe menu
    print("============================================================") 
    print("COPA MANAGER 2026 — FIFA")
    print("============================================================")
    print(f"Status: {len(selecoes)} selecoes | {len(jogadores)} jogadores | {len(partidas)} partidas cadastradas")
    print("------------------------------------------------------------")
    print("--- SELEÇÕES ---")
    print("1. Cadastrar seleção")
    print("2. Listar / ordenar seleções")
    print("3. Buscar seleção por nome")
    print("4. Filtrar por grupo ou confederação")
    print("5. Estatísticas")
    print("--- JOGADORES ---")
    print("6. Cadastrar jogador (vinculado a uma selecao)")
    print("7. Listar / ordenar jogadores")
    print("8. Buscar jogador por nome")
    print("9. Filtrar jogadores")
    print("--- PARTIDAS ---")
    print("10. Cadastrar partida")
    print("11. Listar partidas")
    print("12. Tabela de classificação por grupo")
    print("--- SISTEMA ---")
    print("13. Salvar dados em arquivo")
    print("0. Sair (salva automaticamente)")
    print("============================================================")


Main()