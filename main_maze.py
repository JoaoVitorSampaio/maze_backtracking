# -*- coding: utf-8 -*-
import time
from maze import Maze

# Caminho do arquivo do labirinto
maze_csv_path = "labirinto1.txt"

# Cria e carrega o labirinto
maze = Maze()
maze.load_from_csv(maze_csv_path)

# Inicializa jogador e prêmio ANTES de qualquer execução
maze.init_player()

# Exibe o labirinto em uma thread
maze.run()

# Espera um pouco para a tela abrir (opcional)
time.sleep(0.5)

# Inicia o algoritmo de busca (backtracking com pilha)
maze.backtracking()
