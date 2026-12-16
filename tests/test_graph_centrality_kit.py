import json

from graph_centrality_kit import all_centralities, betweenness_centrality, eigenvector_centrality
from graph_centrality_kit.cli import main

# path a-b-c-d-e : middle c is most central
NODES = ["a", "b", "c", "d", "e"]
EDGES = [["a", "b"], ["b", "c"], ["c", "d"], ["d", "e"]]


def test_betweenness_middle_node():
    scores = betweenness_centrality(NODES, EDGES)
    assert scores["c"] == max(scores.values())
    assert scores["a"] == 0.0


def test_all_measures_and_eigenvector():
    result = all_centralities(NODES, EDGES)
    assert set(result) == {"degree", "closeness", "betweenness", "eigenvector"}
    eigen = eigenvector_centrality(NODES, EDGES)
    assert eigen["c"] >= eigen["a"]


def test_cli(capsys):
    assert main(["--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert "betweenness" in payload
