# Fluxo principal
# Funções e variáveis necessárias
import lib
import os
audio = lib.tocar_som
espera = lib.esperar

#==========Cores==========
os.system('')
RESET = '\033[0m'
CORES = {
    'Azul': '\033[94m',
    'Verde': '\033[92m',
    'Vermelho': '\033[91m',
    'Amarelo': '\033[93m',
    'Preto': '\033[95m', 
}

def colorir(carta):
    for nome, codigo in CORES.items():
        if nome in carta:
            return f'{codigo} {carta} {RESET}'
    return carta

#==========Funções==========
def trocar_turno():
    lib.vez = not lib.vez
    return lib.vez

def mostrar_mao():
    espera(3)
    print('=== Seu baralho ===')
    for i, carta in enumerate(lib.baralho1, start=1):
        print(f'{i} - {colorir(carta)}')
    print('===========')


def jogar_partida():
    espera(1.5)
    nome = input('> Digite o nome do jogador: ').strip()
    if not lib.buscar_jogador(nome):
        espera(1.5)
        print('(!): Jogador não encontrado! Tente cadastrar o jogador!')
        return
    lib.zerar_jogo()
    lib.vez = True
    lib.g_baralho(lib.baralho1)
    lib.g_baralho(lib.baralho2)
    lib.iniciar_mesa()
    audio('sons/clockfight.wav', True, 'tocar')
    while True:
        vez = lib.vez
        if vez:
            espera(1.5)
            print(f'> O adversário tem {len(lib.baralho2)} carta(s).')
            espera(1.5)
            print(f'> Carta jogada por último: {colorir(lib.cartas_jogadas[-1])}')
            mostrar_mao()
        carta = lib.jogar_carta(vez)
        if carta is None:
            trocar_turno()
            continue
        resultado = lib.fim_jogo()
        if resultado is not None:
            break
        trocar_turno()
        if vez:
            lib.aplicar_efeito(carta, lib.baralho1, lib.baralho2)
        else:
            lib.aplicar_efeito(carta, lib.baralho2, lib.baralho1)
    if resultado:
        audio('sons/clockfight.wav', False, 'parar')
        audio('sons/vitoria.wav', False, 'tocar')
        _, msg = lib.registrar_vitoria(nome)
    else:
        audio('sons/clockfight.wav', False, 'parar')
        audio('sons/derrota.wav', False, 'tocar')
        _, msg = lib.registrar_derrota(nome)
    print(msg)


# Exibição
def mostrar_menu():
    while True:
       espera(3)
       print('\n' + '='*20)
       print('     Menu')
       print('='*20)
       print('1. Jogar')
       print('2. Cadastrar Jogador')
       print('3. Mostrar Lista de Jogadores')
       print('4. Atualizar Jogador')
       print('5. Deletar Jogador')
       print('0. Sair')
       print('='*20)
       op = input('> Selecione uma opção: ')
       if op == '1':
        jogar_partida()
       elif op == '2':
        _, msg = lib.criar_jogador(input('> Digite seu nome: '))
        print(msg)
       elif op == '3':
        lib.listar_jogadores()
       elif op == '4':
        antigo = input('> Nome atual: ').strip()
        novo = input('> Novo nome: ')
        _, msg = lib.atualizar_jogador(antigo, novo)
        print(msg)
       elif op == '5':
        _, msg = lib.deletar_jogador(input('> Nome a remover: ').strip())
        print(msg)
       elif op == '0':
        print('> Obrigado! Até mais!')
        break
       else:
        print(lib.failsafe(op))
if __name__ == '__main__':
       mostrar_menu()
