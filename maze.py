# maze.py
import pygame
import numpy as np
import csv
import random
import threading
import time  # Utilizado para ir preenchendo aos poucos


class Maze:

    # Constantes para leitura e visualização
    WALL = 0     # Parede
    HALL = 1     # Corredor
    PLAYER = 2   # Jogador
    PRIZE = 3    # Prêmio

    def __init__(self):
        '''
        Inicializa a matriz de inteiros M que representa a lógica do labirinto
        '''
        self.M = None
        pygame.init()

    def load_from_csv(self, file_path: str):
        '''
        Carrega a matriz binária do labirinto a partir de um arquivo CSV ou TXT.

        Parameters
        ----------
        file_path : str
            Caminho do arquivo contendo a matriz binária (0 = parede, 1 = corredor).
        '''
        with open(file_path, newline='') as csvfile:
            reader = csv.reader(csvfile)
            self.M = np.array([list(map(int, row)) for row in reader])

    def init_player(self):
        '''
        Posiciona o jogador (azul) e o prêmio (amarelo) aleatoriamente em posições válidas.
        '''
        # Posição do jogador
        while True:
            posx = random.randint(2, 39)
            posy = random.randint(2, 39)
            if self.M[posx, posy] == Maze.HALL:
                self.init_pos_player = (posx, posy)
                self.mov_player((posx, posy))
                break

        # Posição do prêmio
        while True:
            posx = random.randint(2, 39)
            posy = random.randint(2, 39)
            if self.M[posx, posy] == Maze.HALL:
                self.M[posx, posy] = Maze.PRIZE
                break

    def find_prize(self, pos: (int, int)) -> bool:
        '''
        Verifica se a posição atual contém o prêmio.

        Parameters
        ----------
        pos : (int, int)
            Posição na matriz.

        Returns
        -------
        bool
            True se for o prêmio, False caso contrário.
        '''
        return self.M[pos[0], pos[1]] == Maze.PRIZE

    def is_free(self, pos: (int, int)) -> bool:
        '''
        Verifica se a posição está livre (corredor ou prêmio).

        Parameters
        ----------
        pos : (int, int)

        Returns
        -------
        bool
        '''
        return self.M[pos[0], pos[1]] in [Maze.HALL, Maze.PRIZE]

    def mov_player(self, pos: (int, int)) -> None:
        '''
        Move o jogador para uma nova posição (marcando-a como jogador).

        Parameters
        ----------
        pos : (int, int)
        '''
        if self.is_free(pos):
            if self.M[pos[0], pos[1]] != Maze.PRIZE:
                self.M[pos[0], pos[1]] = Maze.PLAYER

    def get_init_pos_player(self) -> (int, int):
        '''
        Retorna a posição inicial do jogador.

        Returns
        -------
        (int, int)
        '''
        return self.init_pos_player

    def backtracking(self):
        '''
        Algoritmo de busca em profundidade (backtracking) com pilha.
        '''
        current = self.get_init_pos_player()
        stack = [current]
        visited = []

        while stack:
            point = stack[-1]

            if self.find_prize(point):
                print("🎉 Tesouro encontrado em:", point)
                return True

            visited.append(point)

            neighbors = [
                (point[0] - 1, point[1]),
                (point[0] + 1, point[1]),
                (point[0], point[1] - 1),
                (point[0], point[1] + 1)
            ]

            found_next = False
            for neighbor in neighbors:
                if (0 <= neighbor[0] < self.M.shape[0] and
                    0 <= neighbor[1] < self.M.shape[1] and
                    self.is_free(neighbor) and
                    neighbor not in visited):

                    stack.append(neighbor)
                    self.mov_player(neighbor)
                    time.sleep(0.05)
                    found_next = True
                    break

            if not found_next:
                stack.pop()

        print("❌ Tesouro não encontrado.")
        return False

    def run(self):
        '''
        Inicia a thread de visualização e executa o algoritmo.
        '''
        th = threading.Thread(target=self._display)
        th.start()
        self.backtracking()

    def _display(self, cell_size=15):
        '''
        Visualização gráfica do labirinto com pygame.
        '''
        rows, cols = self.M.shape
        width, height = cols * cell_size, rows * cell_size
        screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Labirinto")

        # Cores
        BLACK = (0, 0, 0)
        GRAY = (192, 192, 192)
        BLUE = (0, 0, 255)
        GOLD = (255, 215, 0)

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    pygame.quit()

            screen.fill(BLACK)

            for y in range(rows):
                for x in range(cols):
                    if self.M[y, x] == Maze.WALL:
                        color = BLACK
                    elif self.M[y, x] == Maze.HALL:
                        color = GRAY
                    elif self.M[y, x] == Maze.PLAYER:
                        color = BLUE
                    elif self.M[y, x] == Maze.PRIZE:
                        color = GOLD

                    pygame.draw.rect(screen, color, (x * cell_size, y * cell_size, cell_size, cell_size))

            pygame.display.flip()
