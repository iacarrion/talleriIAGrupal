# Actividad final: Rescate en un mapa con obstáculos

## Mapa utilizado

El mapa diseñado tiene 8 filas y 8 columnas. `S` representa el inicio, `G` la meta y `#` los obstáculos.

```text
S..#....
.#..##..
.#...#..
.###.#..
...#.#..
##.#....
...#.##.
.#....G.
```

El mapa contiene más de 10 obstáculos y sí permite llegar desde el inicio hasta la meta.

## Tabla comparativa

| Algoritmo | ¿Encontró camino? | Longitud del camino | Observación |
|---|---|---:|---|
| BFS | Sí | 14 | Encontró un camino corto explorando primero los nodos más cercanos. |
| DFS | Sí | 16 | Encontró un camino válido, pero fue más largo. |
| A* | Sí | 14 | Encontró un camino corto usando una heurística para acercarse a la meta. |

## Evidencia de ejecución

Se ejecutó el programa desde la terminal con el comando:

```powershell
python -m examples.mi_rescate
```

También se activó `debug=True` en A* para observar los nodos revisados, el costo acumulado y la prioridad durante la búsqueda.

Resultados obtenidos:

```text
BFS
Longitud: 14

DFS
Longitud: 16

A*
Longitud: 14
```

## Preguntas de análisis

### Fase 1: grafo simple

1. **¿Cuáles son los vecinos de A?**  
Los vecinos de A son B y C, porque son los nodos conectados directamente desde A.

2. **¿Qué nodos no tienen salida?**  
Los nodos que no tienen salida son D y F, porque no están conectados hacia ningún otro nodo.

3. **¿Qué rutas posibles existen desde A hasta F?**  
Las rutas posibles son:
- A → B → E → F
- A → C → F

### Comprensión de los algoritmos

1. **¿Por qué BFS encuentra el camino más corto en grafos sin pesos?**  
Porque BFS explora primero los nodos más cercanos al inicio. Como todos los movimientos tienen el mismo costo, la primera vez que llega a la meta encuentra la ruta más corta.

2. **¿Por qué DFS puede encontrar una ruta más larga?**  
Porque DFS avanza lo más profundo posible por un camino antes de revisar otras opciones. Puede llegar a la meta por una ruta larga aunque exista otra más corta.

3. **¿Qué ventaja tiene A* frente a BFS?**  
A* usa una heurística para priorizar los nodos que parecen estar más cerca de la meta. Por eso puede explorar menos posiciones que BFS y llegar de forma más eficiente.

4. **¿Qué ocurre si la heurística sobreestima el costo real?**  
A* puede dejar de encontrar el camino más corto, porque podría descartar o dar menos prioridad a rutas que en realidad son mejores.

5. **¿Por qué es útil imprimir la frontera durante la depuración?**  
Porque permite observar qué nodos están pendientes de revisar. Así se pueden detectar errores como nodos repetidos, caminos bloqueados o una frontera que no cambia.

## Reflexión final

Durante esta actividad aprendí a aplicar BFS, DFS y A* para encontrar rutas dentro de un mapa con obstáculos. El error que más tiempo tomó resolver fue ejecutar los archivos Python directamente desde la carpeta `examples`. En ese caso, Python no reconocía la carpeta `src` y aparecía un error de importación. Se solucionó ejecutando el programa como módulo con el comando `python -m examples.mi_rescate`.

También comprendí que la frontera contiene las posiciones que todavía faltan por explorar. La estructura de visitados evita que el algoritmo vuelva a recorrer una posición ya revisada, y los padres permiten reconstruir el camino desde la meta hasta el inicio. BFS fue una buena opción porque encontró una ruta corta de 14 posiciones al explorar primero las casillas más cercanas. DFS encontró una solución válida, pero su ruta fue más larga, con 16 posiciones, porque avanza en profundidad antes de probar otros caminos. A* fue el algoritmo más conveniente en este caso, ya que obtuvo una ruta de longitud 14 y usó una heurística para priorizar las posiciones que parecían más cercanas a la meta. Esto hace que pueda buscar de forma más dirigida y eficiente.