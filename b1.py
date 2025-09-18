from simpleai.search import CspProblem, backtrack

constraint_call = 0

def constraint(variables, values):
    """Các quân hậu không được cùng cột, hàng, đường chéo"""
    global constraint_call
    constraint_call += 1

    var1, var2 = variables
    val1, val2 = values 

    return val1 != val2 and abs(var1 - var2) != abs(val1 - val2)


def print_board(solution):
    """In bàn cờ"""
    N = len(solution.keys())
    board = [['.'] * N for _ in range(N)]
    for row, col in solution.items():
        board[row][col] = 'Q'
    for r in board:
        print(' '.join(r))


def build_csp(N):
    variables = list(range(N))
    domains = {var: list(range(5)) for var in variables}
    # tạo cặp giá trị tạo ràng buộc
    constraints = []
    for i in range(N):
        for j in range(i + 1, N):
            constraints.append(((i, j), constraint))

    return CspProblem(variables, domains, constraints)


if __name__ == "__main__":    
    problem = build_csp(5)
    solution = backtrack(problem)

    print("Solution:", solution)
    print_board(solution)