import time
import csv
import numpy as np
from boardEnv import Board, wall, fire, normalPath
from player import Player


def run_game(seed,size= 20,walls = 15,mudPaths = 15,fireSources = 3,vision = 1,omniscient = False,max_steps = 400):
    
    board = Board(size, walls,mudPaths,fireSources, seed)

    # Keep start and goal cells clear at t=0
    goal = (size - 1, size - 1)
    board.gameBoard[0, 0] = normalPath
    board.gameBoard[goal[0], goal[1]] = normalPath
    board.normalBoard[0, 0] = normalPath
    board.normalBoard[goal[0], goal[1]] = normalPath

    player = Player(size=size,vision=vision,location=(0, 0),goal=goal,omniscient=omniscient)
    player.map = board.normalBoard.copy()

    steps = 0
    total_cost = 0.0
    replans = 0
    t0 = time.perf_counter()

    while player.notTerminal and steps < max_steps:
        will_replan = (
            not player.path
            or player.map[player.path[0][0], player.path[0][1]] >= fire
        )

        prev_loc = player.location
        player.takeTurn(board.gameBoard)

        if will_replan:
            replans += 1

        if player.location != prev_loc:
            total_cost += float(board.gameBoard[player.location[0], player.location[1]])

        if not player.notTerminal:
            break

        board.playBoard(player)
        steps += 1

    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    success = player.location == goal

    return {"seed": seed,"success": int(success),"steps": steps, "path_cost": total_cost if success else np.nan,"replans": replans,"runtime_ms": elapsed_ms}


def run_benchmark(num_seeds = 50, size = 20):
    scenarios = [
        {"name": "1. Baseline Environment (15 Walls, 15 Mud, 3 Fires)","params": dict(walls=15, mudPaths=15, fireSources=3)},
        {"name": "2. High Wall Density (45 Walls, 15 Mud, 3 Fires)","params": dict(walls=45, mudPaths=15, fireSources=3)},
        {"name": "3. Heavy Mud Terrain (15 Walls, 50 Mud, 3 Fires)","params": dict(walls=15, mudPaths=50, fireSources=3)},
        {"name": "4. High Dynamic Fire (15 Walls, 15 Mud, 12 Fires)","params": dict(walls=15, mudPaths=15, fireSources=12)},]

    agents = [
        {"label": "Partial Vision (3x3, vision=1)", "vision": 1, "omniscient": False},
        {"label": "Partial Vision (5x5, vision=2)", "vision": 2, "omniscient": False},
        {"label": "Omniscient Baseline (Full Map)", "vision": 1, "omniscient": True},]

    all_rows = []
    print(f"\n=== VALIDATION RESULTS ({num_seeds} seeds per scenario | {size}x{size} grid) ===\n")

    for scenario in scenarios:
        print(f"### {scenario['name']}")
        print("| Agent Configuration | Success Rate | Avg Path Cost (Wins) | Cost Ratio vs Omniscient | Avg Steps | Avg Re-plans | Avg Runtime |")
        print("| :--- | :---: | :---: | :---: | :---: | :---: | :---: |")

        summary_data = {}

        for agent in agents:
            results = []
            for seed in range(num_seeds):
                res = run_game(seed,size,agent["vision"],agent["omniscient"],**scenario["params"])
                results.append(res)
                all_rows.append({"scenario": scenario["name"],"agent": agent["label"],**res})

            win_costs = [r["path_cost"] for r in results if r["success"] == 1]
            win_steps = [r["steps"] for r in results if r["success"] == 1]

            summary_data[agent["label"]] = {
                "success_rate": np.mean([r["success"] for r in results]) * 100.0,
                "avg_cost": np.mean(win_costs) if win_costs else float("nan"),
                "avg_steps": np.mean(win_steps) if win_steps else float("nan"),
                "avg_replans": np.mean([r["replans"] for r in results]),
                "avg_time": np.mean([r["runtime_ms"] for r in results]),
                "results": results
            }

        omni_results = summary_data["Omniscient Baseline (Full Map)"]["results"]

        for agent in agents:
            label = agent["label"]
            s = summary_data[label]

            if label == "Omniscient Baseline (Full Map)":
                ratio_str = "1.00x (Baseline)"
            else:
                paired = [r["path_cost"] / o["path_cost"]for r, o in zip(s["results"], omni_results)if r["success"] == 1 and o["success"] == 1 and o["path_cost"] > 0]
                ratio_str = f"{np.mean(paired):.2f}x" if paired else "N/A"

            cost_str = f"{s['avg_cost']:.1f}" if not np.isnan(s["avg_cost"]) else "N/A"
            step_str = f"{s['avg_steps']:.1f}" if not np.isnan(s["avg_steps"]) else "N/A"

            print(f"| {label} | {s['success_rate']:.1f}% | {cost_str} | {ratio_str} | "f"{step_str} | {s['avg_replans']:.1f} | {s['avg_time']:.2f} ms |")
        print()

    with open("validation_results.csv", mode="w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=all_rows[0].keys())
        writer.writeheader()
        writer.writerows(all_rows)

    print("Exported all episode metrics to 'validation_results.csv'.\n")


if __name__ == "__main__":
    run_benchmark(num_seeds=50, size=20)