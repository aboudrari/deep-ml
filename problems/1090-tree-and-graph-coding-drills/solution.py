def lca(tree, root, p, q):
    if root is None:
        return None
    if root == p or root == q:
        return root
    children = tree.get(root, [None, None])
    left = lca(tree, children[0], p, q)
    right = lca(tree, children[1], p, q)
    if left and right:
        return root
    elif left:
        return left
    else:
        return right

def min_removals(s):
    open = 0
    removed = 0
    for char in s:
        if char == '(':
            open += 1
        elif char == ')':
            if open > 0:
                open -= 1
            else:
                removed += 1
    return open + removed

def word_break(s, words):
    n = len(s)
    dp = [False] * (n+1)
    dp[0] = True
    for i in range(1, n+1):
        for j in range(0, i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[n]

def clone_graph(graph):
    visited = {}
    def dfs(node):
        if node in visited:
            return
        visited[node] = []
        for neighbor in sorted(graph.get(node, [])):
            visited[node].append(neighbor)
            dfs(neighbor)
    for node in graph:
        dfs(node)
    return {k: sorted(v) for k, v in sorted(visited.items())}

def tree_and_graph_drills(task, *args):
    if task == "lca":
        tree, root, p, q = args
        return lca(tree, root, p, q)
    elif task == "min_removals":
        s = args[0]
        return min_removals(s)
    elif task == "word_break":
        s, words = args
        return word_break(s, words)
    elif task == "clone":
        graph = args[0]
        return clone_graph(graph)