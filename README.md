# 🧩 Labirinto com Backtracking

## 📄 Descrição

Esta atividade consiste em um **labirinto implementado em Python**, utilizando:

- **Pygame**: para visualização gráfica do labirinto.
- **NumPy**: para manipulação da matriz que representa o mapa.
- **Algoritmo de Backtracking com pilha**: para encontrar o prêmio a partir de uma posição inicial aleatória.

O objetivo é mover o jogador automaticamente pelo labirinto até encontrar o prêmio, visualizando o processo passo a passo.

---

## 🧠 Lógica do Backtracking

O algoritmo de backtracking foi implementado usando uma **estrutura de pilha**, conforme os seguintes passos:

1. Criar uma pilha vazia.
2. Localizar a posição inicial do jogador e adicioná-la à pilha.
3. Enquanto a pilha não estiver vazia:
   - Retirar a posição do topo.
   - Verificar se contém o prêmio:
     - ✅ Se sim, termina o algoritmo.
     - ❌ Se não, move o jogador e marca a posição como visitada.
   - Verifica os vizinhos (cima, baixo, esquerda, direita):
     - Se forem livres e não visitados, adiciona à pilha.
4. Repete até encontrar o prêmio ou esgotar as possibilidades.

---

## 🗂️ Estrutura dos Arquivos

- `maze.py`: Implementação da classe do labirinto, incluindo o algoritmo de backtracking e visualização com pygame.
- `main_maze.py`: Arquivo principal que executa o labirinto, inicializando jogador e prêmio.
- `labirinto1.txt`: Matriz binária (0 = parede, 1 = corredor) usada como base para construção do labirinto.
- `__pycache__/`: Arquivos compilados automaticamente pelo Python (pode ser ignorado no controle de versão).

---

## ⚙️ Requisitos

Antes de executar, certifique-se de instalar as dependências:

```bash
pip install pygame numpy
```

---

## ▶️ Execução

Para rodar o projeto, execute:

```bash
python main_maze.py
```

Isso abrirá uma janela do Pygame e iniciará o jogador buscando o prêmio automaticamente.

---
