# Fluxo principal
# Funções e variáveis necessárias
import lib
# NÃO definir "turno = lib.vez", mas sim toda vez que for utilizar, use diretamente "lib.vez"
b1 = lib.baralho1
b2 = lib.baralho2
jogo = lib.cartas_jogadas
gerar_baralho = lib.g_baralho
fsafe = lib.failsafe
gerar_numero = lib.g_numero
gerar_cor = lib.g_cor
gerar_carta = lib.g_carta
adicionar_carta = lib.add_carta
coringa = lib.f_coringa
bloqueio = lib.f_bloqueio
mudanca = lib.f_mudanca
j_valida = lib.jogada_valida
jogada = lib.jogar_carta
final = lib.fim_jogo
efeito = lib.aplicar_efeito
iniciar = lib.iniciar_mesa
mostrar_ultima = lib.mostrar_carta
adicionar_p1 = lib.criar_jogador


#função de trocar turno (do main)
def trocar_turno():
    lib.vez = not lib.vez
    return lib.vez


# ============
# 1. Antes do laço: g_baralho(b1), g_baralho(b2) e iniciar_mesa().
#    (jogada_valida usa cartas_jogadas[-1]; com a mesa vazia dá IndexError.)
# 2. Use lib.vez diretamente. 'turno = lib.vez' só copia o valor e fica desatualizado.
#    Para alterar: lib.vez = not lib.vez
# 3. NUNCA reatribua lib.baralho1/baralho2/cartas_jogadas (ex: = []).
#    Para reiniciar a partida, use .clear().
# 4. Cada turno: mostrar a carta do topo (cartas_jogadas[-1]) e a mão
#    numerada a partir do 1 (enumerate(b1, start=1)).
# 5. jogar_carta retorna None quando o jogador/bot comprou: nesse caso NÃO chame aplicar_efeito.
# 6. aplicar_efeito(carta, quem_jogou, quem_sofre):
#    jogador -> (c, b1, b2); bot -> (c, b2, b1).
# 7. Alternar a vez ANTES de aplicar_efeito, porque o bloqueio sobrescreve vez.
# 8. fim_jogo retorna True (jogador ganhou), False (bot ganhou) ou None (continua).
#    Use 'if resultado is not None', nunca 'if fim_jogo():', pois False também é vitória.
#    Chame uma vez só por checagem: ele imprime a mensagem.
# 9. Checar fim_jogo logo após a jogada, antes de aplicar o efeito
#    (senão quem zera a mão com um +4 ainda teria que escolher a cor).
# ============

# Cria o seu baralho
gerar_baralho(b1)

# Cria o baralho do bot
gerar_baralho(b2)

# Exibição
def mostrar_mao():
    print('=== Seu baralho ===')
    for i, carta in enumerate(b1, start=1):
        print(f'{i} - {carta}')
    print('=== === ===')

##Menu do Jogo
def mostrar_menu():
    print('=== Menu ===')
    print("1. Jogar")
    print("2. Cadastrar Jogador")
    print('3. Mostrar Lista de Jogadores')
    print('4. Atualizar Jogador')
    print('5. Deletar Jogador')
    print('0. Sair')
    op = int(input('Selecione uma opção: '))
    if op == 2:
        adicionar_p1(input('Digite seu nome: '))

mostrar_menu()

#iniciar mesa 
iniciar()

while True:
    vez = lib.vez
    if vez == True:
        mostrar_ultima()
        mostrar_mao()
    result_jogada = jogada(lib.vez)
    if result_jogada == None:
        trocar_turno()
        continue
    resultado = final()
    if resultado != None:
        break
    trocar_turno()
    if vez == True:
        efeito(result_jogada, b1, b2)
    else:
        efeito(result_jogada, b2, b1)










    


