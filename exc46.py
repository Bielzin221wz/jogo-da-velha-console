# ---------------- FUNÇÕES DO JOGO ----------------

def criar_tabuleiro():
    return [[" " for _ in range(3)] for _ in range(3)]


def mostrar_tabuleiro(tabuleiro):
    for i in range(3):
        print(" | ".join(tabuleiro[i]))
        if i < 2:
            print("--+---+--")


def fazer_jogada(tabuleiro, linha, coluna, simbolo):
    if tabuleiro[linha][coluna] == " ":
        tabuleiro[linha][coluna] = simbolo
        return True
    else:
        print("⚠️ Posição já ocupada! Tente novamente.")
        return False


def verificar_vitoria(tabuleiro, simbolo):
    # Linhas
    for linha in tabuleiro:
        if all(casa == simbolo for casa in linha):
            return True
    # Colunas
    for c in range(3):
        if all(tabuleiro[l][c] == simbolo for l in range(3)):
            return True
    # Diagonal principal
    if all(tabuleiro[i][i] == simbolo for i in range(3)):
        return True
    # Diagonal secundária
    if all(tabuleiro[i][2 - i] == simbolo for i in range(3)):
        return True
    return False


def verificar_empate(tabuleiro):
    if any(" " in linha for linha in tabuleiro):
        return False
    return True


def alternar_jogador(jogador_atual, jogador1, jogador2):
    return jogador2 if jogador_atual == jogador1 else jogador1


class Jogador:
    def __init__(self, nome, simbolo):
        self.nome = nome
        self.simbolo = simbolo
        self.vitorias = 0

    def ganhar(self):
        self.vitorias += 1


def mostrar_placar(jogador1, jogador2):
    print("\n📊 Placar:")
    print(f"{jogador1.nome}: {jogador1.vitorias} vitórias")
    print(f"{jogador2.nome}: {jogador2.vitorias} vitórias\n")


# ---------------- PROGRAMA PRINCIPAL ----------------

def main():
    print("🎮 Bem-vindo ao Jogo da Velha!\n")

    nome1 = input("Digite o nome do Jogador 1 (X): ")
    nome2 = input("Digite o nome do Jogador 2 (O): ")

    jogador1 = Jogador(nome1, "X")
    jogador2 = Jogador(nome2, "O")

    while True:
        tabuleiro = criar_tabuleiro()
        jogador_atual = jogador1
        vencedor = None

        print("\nNovo jogo iniciado!")
        mostrar_tabuleiro(tabuleiro)

        # Loop do jogo
        while True:
            print(f"\n👉 {jogador_atual.nome} ({jogador_atual.simbolo}), sua vez!")
            try:
                linha = int(input("Digite a linha (0, 1 ou 2): "))
                coluna = int(input("Digite a coluna (0, 1 ou 2): "))
            except ValueError:
                print("⚠️ Entrada inválida! Digite apenas números 0, 1 ou 2.")
                continue

            if linha not in [0,1,2] or coluna not in [0,1,2]:
                print("⚠️ Posição inválida! Use apenas valores 0, 1 ou 2.")
                continue

            if not fazer_jogada(tabuleiro, linha, coluna, jogador_atual.simbolo):
                continue

            mostrar_tabuleiro(tabuleiro)

            if verificar_vitoria(tabuleiro, jogador_atual.simbolo):
                print(f"\n🏆 {jogador_atual.nome} venceu a partida!")
                jogador_atual.ganhar()
                vencedor = jogador_atual
                break

            if verificar_empate(tabuleiro):
                print("\n🤝 Empate!")
                break

            jogador_atual = alternar_jogador(jogador_atual, jogador1, jogador2)

        mostrar_placar(jogador1, jogador2)

        continuar = input("Deseja jogar outra partida? (s/n): ").lower()
        if continuar != "s":
            print("\n👋 Obrigado por jogar!")
            mostrar_placar(jogador1, jogador2)
            break


# ---------------- EXECUÇÃO ----------------
if __name__ == "__main__":
    main()
