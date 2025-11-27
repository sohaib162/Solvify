# Solvify
A visual, interactive, and educational problem-solving toolkit implementing:
- Classical **search algorithms** (BFS, DFS, UCS, Iterative Deepening, Greedy, A*)
- **Graph editor** with draggable nodes, heuristics, and custom edge costs
- **Constraint Satisfaction Problems** (Sudoku, N-Queens)
- **Adversarial Search** (Reversi/Othello) with a Flask AI backend
- A modern UI designed for teaching and experimentation

## Screenshots
<img src="assets/photo_2025-11-27_05-55-53.jpg" width="100%">
<img src="assets/photo_2025-11-27_05-56-01.jpg" width="100%">
<img src="assets/photo_2025-11-27_05-56-25.jpg" width="100%">
<img src="assets/photo_2025-11-27_05-56-31.jpg" width="100%">

## Features Overview

### Search Algorithms
- Breadth-First Search
- Depth-First Search
- Depth-Limited Search
- Iterative Deepening
- Uniform Cost Search
- Greedy Best-First Search
- A* Search

Graph editor capabilities:
- Add/remove nodes
- Add/remove edges
- Edit heuristic values
- Edit edge weights
- Directed / Undirected mode
- Animated visual exploration

### Constraint Satisfaction Problems (CSPs)
Includes:
- **Sudoku Solver** (Backtracking + constraint propagation)
- **12-Queens Solver** (Backtracking)

Each solver displays:
- ASCII board visualization
- Clean UI
- Interactive solve buttons

### Adversarial Search – Reversi (Othello)
- Game logic implemented in Python
- AI agent with heuristic evaluation
- Flask REST API backend
- Interactive HTML/JS frontend

## Project Structure
```
├── README.md
├── solvify.pdf
├── assets/
└── Solvify/
    ├── index.html
    ├── main.py
    ├── Node.py
    ├── PriorityQueue.py
    ├── SearchAgent.py
    ├── css/
    ├── CSPs/
    │   ├── index.html
    │   ├── csp.js
    │   ├── nqueens.js
    │   ├── sudoku.js
    │   └── python/
    │       ├── csp.py
    │       ├── nqueens.py
    │       └── sudoku.py
    └── reversi/
        ├── aihelper.py
        ├── reversi.py
        ├── reversiai.py
        ├── server.py
        └── static/
            ├── client.html
            ├── script.js
            └── style.css
```

## How to Run

###  Search Algorithms Visualizer
```bash
cd Solvify
python3 -m http.server 8000
# Open: http://localhost:8000/index.html
```

###  CSPs
```bash
python3 -m http.server 8000
# Open: http://localhost:8000/CSPs/index.html
```

###  Reversi / Othello AI
```bash
cd Solvify/reversi
python server.py
# Open the frontend: static/client.html
```


##  Technologies
- Python 3
- Brython
- Flask
- JavaScript / HTML / CSS
- Custom search algorithms
- Backtracking CSP solvers

##  Educational Purpose
Solvify helps learners understand:
- Search algorithms
- Heuristics
- Graph exploration
- Constraint satisfaction
- Adversarial search

Ideal for AI students, classes, and demonstrations.

##  License
MIT License

##  Future Improvements
- Save/load graphs
- Better animations
- Local search algorithms
- Monte Carlo Tree Search
- Statistics dashboard
- Exportable search traces

## Contributing
Pull requests and suggestions are welcome!