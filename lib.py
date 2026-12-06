# Jogadores no CSV
import csv
import random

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
            for n, row in enumerate(csv.DictReader(f), start=1):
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


# ================= Jogo =================
# Geração inicial das regras e do baralho
baralho1 = []
baralho2 = []
cartas_jogadas = []
vez = True # PRECISA DE ALTERAÇÃO: inicialmente, a ideia é que 'True' é sua vez, e 'False' e a vez do bot. Se quiser deixar como está, "importe" vez também (lib.vez)

def failsafe(t, m='Entrada inválida, tente novamente!'): # t: Termo incorreto, m: Mensagem
    return f'"{t}": {m}'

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

def f_coringa(q, l): # q: Quantidade (2 ou 4), l: Baralho (lista)
    for i in range(q):
        g_carta(False, False, l)
    if l == baralho1:
        print(f'Você puxa {q} cartas.')
    else:
        print(f'O adversário puxa {q} cartas.')

def f_mudanca(l): # l: Baralho (lista)
    while True:
        n_cor = input('Qual a cor? ').strip().lower()
        if n_cor in ('amarelo', 'azul', 'verde', 'vermelho'):
            mud_cor = n_cor.capitalize()
            g_carta(mud_cor, 14, cartas_jogadas)
            return
        else:
            print(failsafe(n_cor))

def f_bloqueio(l1): # l1: Quem usou a carta
    global vez
    if vez and l1 == baralho1:
        vez = True
    else:
        vez = False

def g_baralho(l): # l: Baralho (lista)
    for i in range(7):
        g_carta(False, False, l)

def jogada_valida(c): # c: Carta a jogar
    if not cartas_jogadas:
        prima = g_carta(False, False, cartas_jogadas)
        print(f'A primeira carta é um {prima}!')
    else:
        ultima_c = cartas_jogadas[-1]
        # Essa parte não está otimizada! 0_o
        if (('0' in ultima_c and '0' in c) or ('1' in ultima_c and '1' in c) or ('+2' in ultima_c and '+2' in c) or ('2' in ultima_c and '2' in c) or ('3' in ultima_c and '3' in c) or ('+4' in ultima_c and '+4' in c) or ('4' in ultima_c and '4' in c) or ('5' in ultima_c and '5' in c) or ('6' in ultima_c and '6' in c) or ('7' in ultima_c and '7' in c) or ('8' in ultima_c and '8' in c) or ('9' in ultima_c and '9' in c)) or (('Vermelho' in ultima_c and 'Vermelho' in c) or ('Verde' in ultima_c and 'Verde' in c) or ('Azul' in ultima_c and 'Azul' in c) or ('Amarelo' in ultima_c and 'Amarelo' in c)) or ('Preto' in c):
            return True
        else:
            return False

def jogar_carta(j): # j: Se é jogador (True para você, False para bot)
    if j:
        # Jogador
        while True:
            pos = input('Qual carta deseja jogar? (Por ordem numérica; ex: primeira carta, número 1, sem começar pelo 0)').strip()
            jogadas_validasJog = []
            for i in range(len(baralho1)):
                if jogada_valida(baralho1[i]):
                    jogadas_validasJog.append(baralho1[i])
            if not jogadas_validasJog:
                print('Sem cartas! Você puxa uma carta.')
                c_puxada = g_carta(False, False, baralho1)
                print(f'Você obteve um {c_puxada}!')
                vez = False
                return baralho1[-1]
            if pos.isdigit():
                pos = int(pos) - 1
                if 1 <= pos + 1 <= len(baralho1):
                    c_ajogar = baralho1[pos]
                    if c_ajogar in jogadas_validasJog:
                        print('Você joga uma carta.')
                        c_jogada = baralho1.pop(pos)
                        cartas_jogadas.append(c_jogada)
                        return c_jogada
                    else:
                        print(failsafe(c_ajogar, 'Jogada inválida, tente novamente com outra carta!'))
                else:
                    print(failsafe(pos))
            else:
                print(failsafe(pos))
    else:
        # Bot
        jogadas_validasBot = []
        for i in range(len(baralho2)):
            if jogada_valida(baralho2[i]):
                jogadas_validasBot.append(baralho2[i])
        if jogadas_validasBot:
            print('O adversário joga uma carta.')
            c_escolhida = random.randint(0, len(jogadas_validasBot)-1)
            c_jogada = baralho2.pop(c_escolhida)
            cartas_jogadas.append(c_jogada)
            return c_jogada
        else:
            c_puxada = g_carta(False, False, baralho2)
            print('Sem cartas! O adversário puxa uma carta.')
            vez = True
            return baralho2[-1]

def fim_jogo():
    rodando = True
    while rodando:
        if len(baralho1) < 1:
            print('O jogo acabou! Você ganhou!')
            rodando = False
            return True
        elif len(baralho2) < 1:
            print('O jogo acabou! O adversário ganhou!')
            rodando = False
            return False
