"""Degree, closeness, betweenness, and eigenvector centrality."""

from __future__ import annotations

from collections import deque


def _adjacency(nodes, edges, directed=False):
    adjacency = {str(n): set() for n in nodes or []}
    for edge in edges or []:
        src, dst = str(edge[0]), str(edge[1])
        adjacency.setdefault(src, set()).add(dst)
        adjacency.setdefault(dst, set())
        if not directed:
            adjacency[dst].add(src)
    return adjacency


def degree_centrality(nodes, edges, directed=False):
    adjacency = _adjacency(nodes, edges, directed=directed)
    n = len(adjacency)
    if n <= 1:
        return {k: 0.0 for k in adjacency}
    return {k: round(len(v) / (n - 1), 10) for k, v in adjacency.items()}


def _bfs_distances(adjacency, source):
    dist = {source: 0}
    queue = deque([source])
    while queue:
        node = queue.popleft()
        for nxt in adjacency.get(node, []):
            if nxt not in dist:
                dist[nxt] = dist[node] + 1
                queue.append(nxt)
    return dist


def closeness_centrality(nodes, edges, directed=False):
    adjacency = _adjacency(nodes, edges, directed=directed)
    n = len(adjacency)
    result = {}
    for node in adjacency:
        dist = _bfs_distances(adjacency, node)
        reachable = len(dist) - 1
        total = sum(dist.values())
        if reachable == 0 or total == 0 or n <= 1:
            result[node] = 0.0
        else:
            # Wasserman-Faust correction for disconnected graphs
            result[node] = round((reachable / (n - 1)) * (reachable / total), 10)
    return result


def betweenness_centrality(nodes, edges, directed=False, normalized=True):
    adjacency = _adjacency(nodes, edges, directed=directed)
    nodes_list = sorted(adjacency)
    score = {n: 0.0 for n in nodes_list}
    for source in nodes_list:
        stack = []
        predecessors = {n: [] for n in nodes_list}
        sigma = dict.fromkeys(nodes_list, 0.0)
        sigma[source] = 1.0
        dist = dict.fromkeys(nodes_list, -1)
        dist[source] = 0
        queue = deque([source])
        while queue:
            node = queue.popleft()
            stack.append(node)
            for nxt in adjacency.get(node, []):
                if dist[nxt] < 0:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
                if dist[nxt] == dist[node] + 1:
                    sigma[nxt] += sigma[node]
                    predecessors[nxt].append(node)
        dependency = dict.fromkeys(nodes_list, 0.0)
        while stack:
            node = stack.pop()
            for pred in predecessors[node]:
                if sigma[node] > 0:
                    dependency[pred] += (sigma[pred] / sigma[node]) * (1 + dependency[node])
            if node != source:
                score[node] += dependency[node]
    if not directed:
        for node in score:
            score[node] /= 2
    if normalized and len(nodes_list) > 2:
        scale = (len(nodes_list) - 1) * (len(nodes_list) - 2)
        if not directed:
            scale /= 2
        for node in score:
            score[node] /= scale
    return {k: round(v, 10) for k, v in score.items()}


def eigenvector_centrality(nodes, edges, max_iter=200, tol=1e-10):
    adjacency = _adjacency(nodes, edges, directed=False)
    keys = sorted(adjacency)
    if not keys:
        return {}
    scores = {k: 1.0 for k in keys}
    for _ in range(max_iter):
        updated = {}
        for node in keys:
            updated[node] = sum(scores[n] for n in adjacency[node])
        norm = sum(v * v for v in updated.values()) ** 0.5
        if norm == 0:
            return {k: 0.0 for k in keys}
        updated = {k: v / norm for k, v in updated.items()}
        delta = sum(abs(updated[k] - scores[k]) for k in keys)
        scores = updated
        if delta < tol:
            break
    return {k: round(v, 10) for k, v in scores.items()}


def all_centralities(nodes, edges, directed=False):
    return {
        "degree": degree_centrality(nodes, edges, directed=directed),
        "closeness": closeness_centrality(nodes, edges, directed=directed),
        "betweenness": betweenness_centrality(nodes, edges, directed=directed),
        "eigenvector": eigenvector_centrality(nodes, edges),
    }
