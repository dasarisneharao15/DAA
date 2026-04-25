# Write a Python program to solve the Travelling Salesperson Problem using the branch and bound technique. 
import sys

N = 4

# Example cost matrix
cost = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

final_path = [None] * (N + 1)
visited = [False] * N
final_res = sys.maxsize


def first_min(adj, i):
    min_val = sys.maxsize
    for k in range(N):
        if adj[i][k] < min_val and i != k:
            min_val = adj[i][k]
    return min_val


def second_min(adj, i):
    first, second = sys.maxsize, sys.maxsize
    for j in range(N):
        if i == j:
            continue
        if adj[i][j] <= first:
            second = first
            first = adj[i][j]
        elif adj[i][j] < second:
            second = adj[i][j]
    return second


def tsp_rec(adj, curr_bound, curr_weight, level, curr_path):
    global final_res, final_path

    if level == N:
        if adj[curr_path[level - 1]][curr_path[0]] != 0:
            curr_res = curr_weight + adj[curr_path[level - 1]][curr_path[0]]
            if curr_res < final_res:
                final_path[:N] = curr_path[:]
                final_path[N] = curr_path[0]
                final_res = curr_res
        return

    for i in range(N):
        if adj[curr_path[level - 1]][i] != 0 and not visited[i]:
            temp = curr_bound
            curr_weight += adj[curr_path[level - 1]][i]

            if level == 1:
                curr_bound -= (first_min(adj, curr_path[level - 1]) +
                               first_min(adj, i)) / 2
            else:
                curr_bound -= (second_min(adj, curr_path[level - 1]) +
                               first_min(adj, i)) / 2

            if curr_bound + curr_weight < final_res:
                curr_path[level] = i
                visited[i] = True

                tsp_rec(adj, curr_bound, curr_weight, level + 1, curr_path)

            curr_weight -= adj[curr_path[level - 1]][i]
            curr_bound = temp
            visited[i] = False


def tsp(adj):
    curr_bound = 0
    curr_path = [-1] * (N + 1)

    for i in range(N):
        curr_bound += (first_min(adj, i) + second_min(adj, i))

    curr_bound = curr_bound // 2

    visited[0] = True
    curr_path[0] = 0

    tsp_rec(adj, curr_bound, 0, 1, curr_path)

    print("Minimum cost:", final_res)
    print("Path:", final_path)


# Run
tsp(cost)