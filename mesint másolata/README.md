# Beadandó — Mesterséges Intelligencia Alapok (Python verzió) — Javított változat

Ez a csomag a **teljes, javított projektet** tartalmazza: forráskód (`src/search`), tesztek (`tests`), valamint a feladat során kiegészített és javított keresőalgoritmusok (Branch-and-Bound, Best-First, Graph/Path implementációk stb.).

## Gyorsindítás (VS Code)
1. Nyisd meg a mappa tartalmát VS Code-ban (Open Folder → válaszd ezt a projektet).  
2. (Ajánlott) Hozz létre és aktiválj egy virtuális környezetet:  
   - `python -m venv .venv`  
   - Windows: `.venv\Scripts\activate`  macOS/Linux: `source .venv/bin/activate`  
3. Telepítsd a dev függőségeket (ha szükséges). A projekt jelenlegi állapotában nincs külső függőség a tesztek futtatásához.  
4. A VS Code bal oldali Run and Debug paneljén találod a konfigurációkat, vagy a terminálból futtasd:  
   - `python -m pytest -q`  (a projekt gyökeréből)  
5. A `tests/resources/graphs.json` tartalmazza a három tesztgráfot és az elvárt útvonalakat.

## Mappa szerkezet (fontosabb fájlok)
- `src/search/graph.py` — Node, Edge, Path, Graph implementáció.
- `src/search/algorithms/` — DFS, BFS, Beam, Hill-Climbing, Best-First, Branch-and-Bound, A* implementációk.
- `tests/` — pytest tesztek és a `resources/graphs.json` fájl.
- `.vscode/` — (ha engedélyezve) futtatási konfigurációk.

## Megjegyzések
- A Branch-and-Bound implementáció támogatja a heurisztikát és az "extended list" opciót (kiterjesztési lista) – ezek a `algorithm_registry.py`-ben paraméterezve vannak.
- A Best-First algoritmus greedy módon a csúcs heurisztikáját használja prioritásként (a tesztek elvárásai szerint).
- Ha szeretnéd, készítek egy rövid futtatható példát (`example.py`), ami egy adott algoritmust lefuttat egy gráfon és kiírja az útvonalat.