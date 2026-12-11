# Imports
import csv
import random
import winsound
import time

# ================== CSV ==================
ARQUIVO = "jogadores.csv"
CAMPOS = ["Nome", "Vitórias", "Derrotas", "Pontos"]

def salvar_jogadores(jogadores):
    with open(ARQUIVO, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writeheader()
        for jogador in jogadores:
            writer.writerow(jogador)

def carrega_jogadores():
    jogadores = []
    try:
        with open(ARQUIVO, "r", encoding="utf-8", newline="") as f:
            for n, row in enumerate(csv.DictReader(f), start=2):
                try:
                    row["Vitórias"] = int(row["Vitórias"])
                    row["Derrotas"] = int(row["Derrotas"])
                    row["Pontos"] = int(row["Pontos"])
                    jogadores.append(row)
                except ValueError:
                    print(f"Erro ao ler os dados da linha {n} do arquivo CSV.")
    except FileNotFoundError:
        pass
    return jogadores

# ================== CRUD ==================

def buscar_jogador(nome):
    nome = nome.strip().lower()
    for j in carrega_jogadores():
        if j["Nome"].strip().lower() == nome:
            return j
    return None

# Vitórias 
def registrar_vitoria(nome):
    jogador = buscar_jogador(nome)
    if jogador:
        jogador["Vitórias"] += 1
        jogador["Pontos"] += 3
        jogadores = carrega_jogadores()
        for i, j in enumerate(jogadores):
            if j["Nome"].strip().lower() == nome.strip().lower():
                jogadores[i] = jogador
                break
        salvar_jogadores(jogadores)
        return True, "Vitória registrada."
    return False, "Jogador não encontrado."

# Derrotas
def registrar_derrota(nome):
    jogador = buscar_jogador(nome)
    if jogador:
        jogador["Derrotas"] += 1
        jogadores = carrega_jogadores()
        for i, j in enumerate(jogadores):
            if j["Nome"].strip().lower() == nome.strip().lower():
                jogadores[i] = jogador
                break
        salvar_jogadores(jogadores)
        return True, "Derrota registrada."
    return False, "Jogador não encontrado."

# Criar
def criar_jogador(nome):
    nome = nome.strip()
    if not nome:
        return False, "O nome não pode ser vazio."
    if buscar_jogador(nome):
        return False, "Já existe um jogador com este nome."
    jogadores = carrega_jogadores()
    jogadores.append({"Nome": nome, "Vitórias": 0, "Derrotas": 0, "Pontos": 0})
    salvar_jogadores(jogadores)
    return True, "Jogador criado."

# Ler
def listar_jogadores():
    jogadores = carrega_jogadores()
    if not jogadores:
        print("Nenhum jogador cadastrado.")
        return
    print("Jogadores cadastrados:")
    for i,j in enumerate(jogadores, start=1):
        print(f"{i}. {j['Nome']} - Vitórias: {j['Vitórias']}, Derrotas: {j['Derrotas']}, Pontos: {j['Pontos']}")
    return jogadores

# Atualizar
def atualizar_jogador(antigo, novo):
    novo = novo.strip()
    if not novo:
        return False, "O nome não pode ser vazio."
    if buscar_jogador(novo):
        return False, "Já existe um jogador com este nome."
    jogadores = carrega_jogadores()
    for j in jogadores:
        if j["Nome"].lower() == antigo.lower():
            j["Nome"] = novo
            salvar_jogadores(jogadores)
            return True, "Nome atualizado"
    return False, "Jogador não encontrado."

# Deletar
def deletar_jogador(nome):
    jogadores = carrega_jogadores()
    restantes = []

    for j in jogadores:
        if j["Nome"].lower() != nome.lower():
            restantes.append(j)

    if len(restantes) == len(jogadores):
        return False, "Jogador não encontrado."

    salvar_jogadores(restantes)
    return True, "Jogador removido"



# ================= Jogo =================
# Geração inicial das regras e do baralho
baralho1 = []
baralho2 = []
cartas_jogadas = []
vez = True # 'True' é sua vez, e 'False' e a vez do bot

def failsafe(t, m='Entrada inválida, tente novamente!'): # t: Termo incorreto, m: Mensagem
    return f'(!): "{t}" - {m}'

def tocar_som(nome, loop=False, op='tocar'): # nome: Nome da música/som, loop: Se vai loopar (False/True), op: O que vai fazer, 
    if op.strip().lower() in ('t', 'tocar'):
        if loop:
            winsound.PlaySound(nome, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)
        else:
            winsound.PlaySound(nome, winsound.SND_FILENAME | winsound.SND_ASYNC)
    else:
        winsound.PlaySound(None, 0)

def esperar(t): # t: Tempo
    time.sleep(t)

def g_numero():
    numero = random.randint(0, 13)
    return numero

def g_cor():
    cor = random.randint(0, 3)
    if cor == 0:
        return "Azul"
    elif cor == 1:
        return "Verde"
    elif cor == 2:
        return "Vermelho"
    elif cor == 3:
        return "Amarelo"

def add_carta(n, c, l): # n: Número, c: Cor, l: Baralho (lista)
    if c == 'Preto':
        l.append(f'{n}')
    else:
        l.append(f'{n} {c}')

def g_carta(n, c, l): # n: Número, c: Cor, l: Baralho (lista)
    numero = n or g_numero()
    cor = c or g_cor()
    if numero == 10: # +2
        numero = '+2'
        add_carta(numero, cor, l)
    elif numero == 11: # +4
        numero = '+4 (Preto)'
        cor = 'Preto'
        add_carta(numero, cor, l)
    elif numero == 12: # Mudança de cor
        numero = 'Mudança de cor (Preto)'
        cor = 'Preto'
        add_carta(numero, cor, l)
    elif numero == 13: # Bloqueio
        numero = 'Bloqueio'
        add_carta(numero, cor, l)
    elif numero == 14: # Mudança de cor usada
        numero = 'Sem número'
        add_carta(numero, cor, l)
    else:
        add_carta(numero, cor, l)
    return l[-1]

def f_mudanca(j): # j: Jogador (se é jogador ou bot)
    if j:
        while True:
            esperar(1.5)
            n_cor = input('> Qual a cor? ').strip().lower()
            if n_cor in ('amarelo', 'azul', 'verde', 'vermelho'):
                mud_cor = n_cor.capitalize()
                c_mudada = g_carta(14, mud_cor, cartas_jogadas)
                return c_mudada
            else:
                print(failsafe(n_cor))
    else:
        mud_cor = g_cor()
        c_mudada = g_carta(14, mud_cor, cartas_jogadas)
        return c_mudada

def f_coringa(q, l): # q: Quantidade (2 ou 4), l: Baralho (lista)
    for i in range(q):
        g_carta(None, None, l)
    if l is baralho1:
        esperar(1.5)
        print(f'> Você puxa {q} cartas.')
    else:
        esperar(1.5)
        print(f'> O adversário puxa {q} cartas.')

def f_bloqueio(l): # l: Quem usou a carta
    global vez
    vez = l is baralho1

def g_baralho(l): # l: Baralho (lista)
    for i in range(7):
        g_carta(None, None, l)

def iniciar_mesa():
    prima = g_carta(None, None, cartas_jogadas)
    if ('+' in prima) or ('Preto' in prima) or ('Bloqueio' in prima):
        cartas_jogadas.remove(prima)
        iniciar_mesa()
    else:
        return True

def aplicar_efeito(c, l1, l2): # c: Carta, l1: Baralho (lista, quem jogou a carta), l2: Baralho (lista, quem será afetado)
    if ('+2' in c):
        f_coringa(2, l2)
        f_bloqueio(l1)
    elif ('+4' in c):
        f_coringa(4, l2)
        f_mudanca(l1 is baralho1)
        f_bloqueio(l1)
    elif ('Bloqueio' in c):
        f_bloqueio(l1)
    elif ('Mudança' in c):
        f_mudanca(l1 is baralho1)

def jogada_valida(c): # c: Carta a jogar
    ultima_c = cartas_jogadas[-1]
    valores = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '+2', 'Bloqueio']
    cores = ['Azul', 'Verde', 'Vermelho', 'Amarelo']
    if 'Preto' in c:
        return True
    for valor in valores:
        if ultima_c.startswith(valor) and c.startswith(valor):
            return True
    for cor in cores:
        if cor in ultima_c and cor in c:
            return True
    return False

def jogar_carta(j): # j: Se é jogador (True para você, False para bot)
    if j:
        # Jogador
        while True:
            jogadas_validasJog = []
            for i in range(len(baralho1)):
                if jogada_valida(baralho1[i]):
                    jogadas_validasJog.append(baralho1[i])
            if not jogadas_validasJog:
                esperar(1.5)
                print('> Sem cartas disponíveis! Você puxa uma carta.')
                c_puxada = g_carta(None, None, baralho1)
                esperar(1.5)
                print(f'> Você obteve um {c_puxada}!')
                if jogada_valida(c_puxada):
                    esperar(1.5)
                    resposta = input('> Jogar esta carta? ').strip().lower()
                    if resposta in ('s', 'sim', 'y', 'yes'):
                        cartas_jogadas.append(baralho1.pop())
                        return c_puxada
                return None
            pos = input('> Por ordem numérica, qual carta deseja jogar? ').strip()
            entrada = pos
            if pos.isdigit():
                pos = int(pos) - 1
                if 0 <= pos < len(baralho1):
                    c_ajogar = baralho1[pos]
                    if c_ajogar in jogadas_validasJog:
                        esperar(1.5)
                        print('> Você joga uma carta.')
                        c_jogada = baralho1.pop(pos)
                        cartas_jogadas.append(c_jogada)
                        return c_jogada
                    else:
                        print(failsafe(c_ajogar, 'Jogada inválida, tente novamente com outra carta!'))
                else:
                    print(failsafe(entrada))
            else:
                print(failsafe(entrada))
    else:
        # Bot
        jogadas_validasBot = []
        for i in range(len(baralho2)):
            if jogada_valida(baralho2[i]):
                jogadas_validasBot.append(baralho2[i])
        if jogadas_validasBot:
            esperar(1.5)
            print('> O adversário joga uma carta.')
            c_escolhida = random.randint(0, len(jogadas_validasBot)-1)
            c_jogada = jogadas_validasBot[c_escolhida]
            baralho2.remove(c_jogada)
            cartas_jogadas.append(c_jogada)
            return c_jogada
        else:
            esperar(1.5)
            print('> O adversário não tem cartas disponíveis! Ele puxa uma carta.')
            c_puxada = g_carta(None, None, baralho2)
            if jogada_valida(c_puxada):
                esperar(1.5)
                print(f'> O adversário obteve um {c_puxada} e jogou a carta.')
                cartas_jogadas.append(baralho2.pop())
                return c_puxada
            return None

def mostrar_carta():
    print(f'> Carta jogada por último: {cartas_jogadas[-1]}')
    return cartas_jogadas[-1]

def zerar_jogo(): # l: Baralho (lista)
    baralho1.clear()
    baralho2.clear()
    cartas_jogadas.clear()

def fim_jogo():
    if len(baralho1) < 1:
        print('(!): O jogo acabou! Você ganhou! Parabéns!')
        zerar_jogo()
        return True
    elif len(baralho2) < 1:
        print('(!): O jogo acabou! O adversário ganhou!')
        zerar_jogo()
        return False
    else:
        return None

