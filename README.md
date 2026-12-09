# Hazard-Board-Path-Replanner
An AI pathfinding agent navigating a 2D grid environment with static walls, weighted terrain (mud), and moving hazards (fire) under partial observability.

## Overview
Unlike static shortest-path problems the environment changes dynamically at each time step. The agent begins with knowledge of the static maze layout with only the walls and updates its internal map using a local vision radius (3 × 3 or 5 × 5). Whenever its planned route is obstructed or doesn't exist, the agent recalculates an optimal path using weighted A* search (f(n) = g(n) + h(n)) with a Manhattan distance heuristic.

## Repository Structure
* `boardEnv.py` — 2D NumPy grid environment, obstacle generation, and dynamic fire movement.
* `player.py` — Pathfinding agent featuring local vision, weighted A* search, and dynamic re-planning.
* `validation.py` — Multi-seed benchmarking suite comparing partial-vision agents (`vision=1`, `vision=2`) against an omniscient full-knowledge agent across 4 environment scenarios.


## Installation & Setup
Requires **Python 3.10+** (uses `match/case` syntax) and `numpy`.

```bash
git clone https://github.com/Phander25/Hazard-Board-Path-Replanner
cd <Re-planner location>
pip install numpy
```

## How to Run

### 1. Run Validation Benchmarks
Runs 50 seeded episodes per scenario across all three agent configurations and outputs summary tables + `validation_results.csv`:
```bash
python validation.py
```

### 2. Run a Single Episode
you can replace the values in the parameters below with your desired settings
```python
from boardEnv import Board
from player import Player

board = Board(size=20, walls=15, mudPaths=15, fireSources=3, seed=1)
player = Player(size=20, vision=2, location=(0, 0), goal=(19, 19))
player.map = board.normalBoard.copy()

while player.notTerminal:
    player.takeTurn(board.gameBoard)
    board.playBoard(player)
```

## Environment & Tile Weights

| Tile Type | Matrix Value | Passable? | Description |
| :--- | :---: | :---: | :--- |
| **Normal Path** | `1` | Yes | Standard movement cost (`+1`). |
| **Mud Path** | `5` | Yes | High-cost terrain (`+5`); avoided unless detouring is more expensive. |
| **Fire** | `99998` | No | Dynamic hazard that moves randomly each turn (`playBoard`). |
| **Wall** | `99999` | No | Static impassable obstacle known to the agent at $t=0$. |

## Agent Configurations
* **Partial Vision (`vision=1`):** Perceives a 3 by 3 window centered on its current location.
* **Partial Vision (`vision=2`):** Perceives a 5 by 5 window centered on its current location.
* **Omniscient Baseline (`omniscient=True`):** Sees the entire board at every step; used to measure efficiency loss caused by incomplete information.
