"""
* Author: Manuel Di Lullo (https://github.com/manueldilullo)
* Description: Approximization algorithm for minimum vertex cover problem.
               Greedy Approach. Uses graphs represented with an adjacency list
URL: https://mathworld.wolfram.com/MinimumVertexCover.html
URL: https://cs.stackexchange.com/questions/129017/greedy-algorithm-for-vertex-cover
"""

import heapq


def greedy_min_vertex_cover(graph: dict[int, list[int]]) -> set[int]:
    """
    Greedy APX Algorithm for min Vertex Cover
    @input: graph (graph stored in an adjacency list where each vertex
            is represented with an integer)
    @example:
    >>> graph = {0: [1, 3], 1: [0, 3], 2: [0, 3, 4], 3: [0, 1, 2], 4: [2, 3]}
    >>> greedy_min_vertex_cover(graph)
    {0, 1, 2, 4}

    Empty graph:
    >>> empty_graph: dict[int, list[int]] = {}
    >>> cover = greedy_min_vertex_cover(empty_graph)
    >>> cover == set()
    True

    Single edge (every edge has at least one endpoint in the cover):
    >>> single_edge = {0: [1], 1: [0]}
    >>> edges = [(u, v) for u, nbrs in single_edge.items() for v in nbrs]
    >>> cover = greedy_min_vertex_cover(single_edge)
    >>> all(u in cover or v in cover for u, v in edges)
    True

    Star graph (center 0 connected to leaves 1..4):
    >>> star = {0: [1, 2, 3, 4], 1: [0], 2: [0], 3: [0], 4: [0]}
    >>> edges = [(u, v) for u, nbrs in star.items() for v in nbrs]
    >>> cover = greedy_min_vertex_cover(star)
    >>> cover == {0} and all(u in cover or v in cover for u, v in edges)
    True

    Cycle graph (4-cycle):
    >>> cycle = {0: [1, 3], 1: [0, 2], 2: [1, 3], 3: [2, 0]}
    >>> edges = [(u, v) for u, nbrs in cycle.items() for v in nbrs]
    >>> cover = greedy_min_vertex_cover(cycle)
    >>> all(u in cover or v in cover for u, v in edges)
    True

    Graph with an isolated vertex:
    >>> isolated = {0: [1], 1: [0], 2: []}
    >>> edges = [(u, v) for u, nbrs in isolated.items() for v in nbrs]
    >>> cover = greedy_min_vertex_cover(isolated)
    >>> 2 not in cover and all(u in cover or v in cover for u, v in edges)
    True

    Erroneous input (non-dict):
    >>> greedy_min_vertex_cover([0, 1])  # type: ignore[arg-type]
    Traceback (most recent call last):
        ...
    TypeError: graph must be a dict
    """
    if not isinstance(graph, dict):
        msg = "graph must be a dict"
        raise TypeError(msg)
    # queue used to store nodes and their rank
    queue: list[list] = []

    # for each node and his adjacency list add them and the rank of the node to queue
    # using heapq module the queue will be filled like a Priority Queue
    # heapq works with a min priority queue, so I used -1*len(v) to build it
    for key, value in graph.items():
        # O(log(n))
        heapq.heappush(queue, [-1 * len(value), (key, value)])

    # chosen_vertices = set of chosen vertices
    chosen_vertices = set()

    # while queue isn't empty and there are still edges
    #   (queue[0][0] is the rank of the node with max rank)
    while queue and queue[0][0] != 0:
        # extract vertex with max rank from queue and add it to chosen_vertices
        argmax = heapq.heappop(queue)[1][0]
        chosen_vertices.add(argmax)

        # Remove all arcs adjacent to argmax
        for elem in queue:
            # if v haven't adjacent node, skip
            if elem[0] == 0:
                continue
            # if argmax is reachable from elem
            # remove argmax from elem's adjacent list and update his rank
            if argmax in elem[1][1]:
                index = elem[1][1].index(argmax)
                del elem[1][1][index]
                elem[0] += 1
        # re-order the queue
        heapq.heapify(queue)
    return chosen_vertices


if __name__ == "__main__":
    import doctest

    doctest.testmod()

    graph = {0: [1, 3], 1: [0, 3], 2: [0, 3, 4], 3: [0, 1, 2], 4: [2, 3]}
    print(f"Minimum vertex cover:\n{greedy_min_vertex_cover(graph)}")
