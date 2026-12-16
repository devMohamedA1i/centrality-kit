# graph-centrality-kit

Degree, closeness (Wasserman–Faust), Brandes betweenness, and eigenvector centrality for directed and undirected graphs. Built with Python for graph algorithms, solvers, and knowledge graphs, it is designed to run locally and be exercised entirely offline in tests.

## Problem

Centrality ranks influence differently per question: hubs, bridges, spreaders. This kit computes all four measures with standard normalizations.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Demo centralities:

```bash
graph-centrality-kit --json
```

3. Directed variant:

```bash
graph-centrality-kit graph.json --directed --json
```

## Architecture

Betweenness uses Brandes accumulation over BFS shortest-path DAGs. Closeness applies the Wasserman–Faust correction so disconnected components stay comparable; eigenvector power-iterates to the principal eigenvector.

## Usage

```python
from graph_centrality_kit import betweenness_centrality

print(betweenness_centrality(nodes, edges)["c"])
```

CLI flags: optional positional `graph`, `--directed`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
