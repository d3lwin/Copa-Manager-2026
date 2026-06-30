import os
from functools import reduce

def ler_inteiro(mensagem):
    # validação de entrada
    while True:
        try:
            return int(input(mensagem))
            break
        except:
            print("Valor inválido! Tente novamente")


def ordenar_por_atributo(lista, atributo):
    #Recebe uma lista e um atributo e retorna uma lista ordenada
    decrescente = ler_inteiro("Deseja ordenar em qual ordem?\n (1 - Crescente / 2 - Decrescente)\n")
    while True: #Verificando se é decrescente/crescente
            if decrescente == 1:
                return(ordenar_cres(lista, atributo))
                break
            elif decrescente == 2:
                return(ordenar_decres(lista, atributo))
                break
            else:
                print("Valor inválido! Tente novamente.")
                decrescente = ler_inteiro("Deseja ordenar em qual ordem?\n (1 - Crescente / 2 -Decrescente)\n")


def ordenar_cres(lista, atributo):
    #Ordena listas em ordem crescente
    return(sorted(lista, key=lambda x:obter_atributo(x, atributo)))


def ordenar_decres(lista, atributo):
    #Ordena listas em ordem decrescente
    return(sorted(lista, key=lambda x:obter_atributo(x, atributo), reverse=True))


def buscar_por_texto(lista, texto, atributo):
    #Procura itens numa lista usando uma string como atributo
    lista_filtrada = []
    for i in lista:
        if texto.upper() in i[atributo].upper():
            lista_filtrada.append(i)

    return lista_filtrada
    

def limpar_tela():
    #Limpa a tela do terminal
    # os.name pode ser 'nt' (Windows) ou 'posix' (Linux/macOS)
    if os.name == 'nt': os.system('cls')
    else: os.system('clear')


def filtrar_por_atributo(lista, atributo, filtro):
    #Recebe uma lista e retorna uma lista filtrada via igualdade
    lista_filtrada = []
    for i in lista:
        if i[atributo] == filtro:
            lista_filtrada.append(i)

    return lista_filtrada


def comparar_por_atributo_maior(lista, atributo, filtro):
    #Recebe uma lista e retorna uma lista filtrada via desigualdade
    lista_filtrada = []
    for i in lista:
        if i[atributo] > filtro:
            lista_filtrada.append(i)

    return lista_filtrada


def obter_maior_id(lista):
    #Procura o maior id de uma lista de dicionários
    maior_id = 0
    for i in lista:
        if i["id"] > maior_id:
            maior_id = i["id"]

    return maior_id


def obter_selecao(selecoes, id_selecao):
    #Recebe uma lista de seleções e um id e retorna o nome da seleção
    for i in selecoes:
        if i["id"] == id_selecao:
            return i["nome"]


def obter_atributo(item, atributo):
    #Recebe um item e retorna o atributo especificado
    return item[atributo]


def mostrar_estatisticas(jogadores, selecoes, selecao):
    #Filtra os jogadores por seleção
    jogadores_filtrados = filtrar_por_atributo(jogadores, "selecao_id", selecao["id"])

    #Calculando variáveis auxiliares
    gols_elenco = somar_gols_jogadores(jogadores_filtrados)
    atacantes = filtrar_por_atributo(jogadores_filtrados, "posicao", "Atacante")
    print(atacantes)
    atacantes_mais_2gols = comparar_por_atributo_maior(atacantes, "gols", 2)
    soma_idades = somar_idades(jogadores_filtrados)
    media_idades = soma_idades / len(jogadores_filtrados)
    artilheiro = reduce(comparar_gols, jogadores_filtrados)

    #Imprimindo estatísticas
    print(f"- Total de jogadores: {len(jogadores)}")
    print(f"- Total de gols do elenco: {gols_elenco}")
    print(f"- Média de idade: {media_idades} anos")
    print(f"-Atacantes com +2 gols: {montar_string_nome(atacantes_mais_2gols, ", ")}")
    print(f"Artilheiro do time: {artilheiro["nome"]} ({obter_selecao(selecoes, artilheiro["selecao_id"])}) - {artilheiro["gols"]} gols")
    input()


def somar_gols_jogadores(jogadores):
        #Recebe uma lisa de jogadores e retorna a soma de seus gols
        soma = 0
        for i in jogadores:
            soma += i["gols"]
        return soma


def montar_string_nome(lista, separador):
    #Recebe uma lista e um separador e concatena os itens da lista numa string usando o separador
    #entre eles.
    string = ""
    for i in range(len(lista)):
        if i < len(lista)-1: #Se não for o último, coloca separador
            string += f"{lista[i]["nome"]}{separador}"
        else: #Se for, não coloca separador.
            string += f"{lista[i]["nome"]}."
    
    if string == "": return "Nenhum nome encontrado!"
    return string


def somar_idades(jogadores):
    #Recebe uma lisa de jogadores e retorna a soma de suas idades
    soma = 0
    for i in jogadores:
        soma += i["idade"]
    return soma


def comparar_gols(jogador1, jogador2):
    #Recebe dois jogadores e retorna o jogador com mais gols
    if jogador1["gols"] > jogador2["gols"]:
        return jogador1
    else:
        return jogador2