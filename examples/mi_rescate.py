from pathlib import Path
from src.grid_search import (
    load_grid_from_file,
    bfs_grid,
    dfs_grid,
    astar_grid,
    render_grid_with_path
)

BASE_DIR = Path(__file__).resolve().parents[1]

def mostrar_resultado(nombre, grid, camino):
    print("\n" + "-" * 60)
    print(nombre)
    print("Camino:", camino)
    print("Longitud:", len(camino))
    print(render_grid_with_path(grid, camino))

def main():
    ruta_mapa = BASE_DIR / "data" / "rescate.txt"
    grid = load_grid_from_file(str(ruta_mapa))

    mostrar_resultado("BFS", grid, bfs_grid(grid))
    mostrar_resultado("DFS", grid, dfs_grid(grid))
    mostrar_resultado("A*", grid, astar_grid(grid, debug=True))

if __name__ == "__main__":
    main()