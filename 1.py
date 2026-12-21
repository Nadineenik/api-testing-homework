def solve():
    rows = 5
    total_vertices = sum(range(1, rows + 1))  # 1+2+3+4+5 = 15

    # ГЛАВНОЕ ИСПРАВЛЕНИЕ: создаём список из total_vertices отдельных пустых списков []
    adj = [[] for _ in range(total_vertices)]

    def get_index(r, c):
        return sum(range(r)) + c

    for r in range(rows):
        for c in range(r + 1):
            idx = get_index(r, c)

            # Горизонтальные рёбра: (r, c) — (r, c+1)
            if c < r:
                neighbor_h = get_index(r, c + 1)
                adj[idx].append(neighbor_h)
                adj[neighbor_h].append(idx)

            # Наклонные вниз-вправо: (r, c) — (r+1, c)
            if r < rows - 1:
                neighbor_dr = get_index(r + 1, c)
                adj[idx].append(neighbor_dr)
                adj[neighbor_dr].append(idx)

            # Наклонные вниз-влево: (r, c) — (r+1, c+1)
            if r < rows - 1:
                neighbor_dl = get_index(r + 1, c + 1)
                adj[idx].append(neighbor_dl)
                adj[neighbor_dl].append(idx)

    def is_safe(v, color_array, c):
        for neighbor in adj[v]:
            if neighbor < v and color_array[neighbor] == c:
                return False
        return True

    def backtrack(v, color_array, k):
        if v == total_vertices:
            return 1

        count = 0
        for c in range(k):
            if is_safe(v, color_array, c):
                color_array[v] = c
                count += backtrack(v + 1, color_array, k)
                color_array[v] = -1
        return count

    colors_3 = [-1] * total_vertices
    ans_3 = backtrack(0, colors_3, 3)

    colors_4 = [-1] * total_vertices
    ans_4 = backtrack(0, colors_4, 4)

    return ans_3, ans_4

if __name__ == "__main__":
    res_3, res_4 = solve()
    print(f"{res_3} {res_4}")
