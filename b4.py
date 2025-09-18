import time, random
from simpleai.search import backtrack, hill_climbing, simulated_annealing
from b2 import build_csp


class NQueensProblem:
    def __init__(self, N):
        self.N = N
        self.initial_state = tuple(random.randint(0, N-1) for _ in range(N))

    def actions(self, state):
        actions = []
        for row in range(self.N):
            for col in range(self.N):
                if col != state[row]:
                    actions.append((row, col))
        return actions

    def result(self, state, action):
        row, col = action
        new_state = list(state)
        new_state[row] = col
        return tuple(new_state)

    def value(self, state):
        non_attacking = 0
        for i in range(self.N):
            for j in range(i + 1, self.N):
                if state[i] != state[j] and abs(state[i] - state[j]) != abs(i - j):
                    non_attacking += 1
        return non_attacking
    
    def cost(self, state1, action, state2):
        """Chi phí cho mỗi bước"""
        return 1


def ga_nqueens(N, population_size=50, generations=200, mutation_rate=0.1):
    def fitness(state):
        non_attacking = 0
        for i in range(N):
            for j in range(i + 1, N):
                if state[i] != state[j] and abs(state[i] - state[j]) != abs(i - j):
                    non_attacking += 1
        return non_attacking

    def crossover(p1, p2):
        point = random.randint(1, N-2)
        return p1[:point] + p2[point:]

    def mutate(state):
        state = list(state)
        if random.random() < mutation_rate:
            row = random.randint(0, N-1)
            col = random.randint(0, N-1)
            state[row] = col
        return tuple(state)

    # init population
    population = [tuple(random.randint(0, N-1) for _ in range(N)) for _ in range(population_size)]

    for _ in range(generations):
        population = sorted(population, key=fitness, reverse=True)
        if fitness(population[0]) == (N*(N-1))//2:
            return population[0], fitness(population[0])
        next_gen = population[:10]  # elitism
        while len(next_gen) < population_size:
            p1, p2 = random.sample(population[:20], 2)
            child = crossover(p1, p2)
            child = mutate(child)
            next_gen.append(child)
        population = next_gen
    return population[0], fitness(population[0])


def evaluate_csp(N, inference=False):
    problem = build_csp(N)
    start = time.perf_counter()
    solution = backtrack(problem, inference=inference)
    end = time.perf_counter()
    return solution, (end-start)*1e6

def evaluate_local(problem, algo):
    start = time.perf_counter()
    result = algo(problem)
    end = time.perf_counter()
    return result.state, problem.value(result.state), (end-start)*1e6

def evaluate_ga(N):
    start = time.perf_counter()
    solution, val = ga_nqueens(N)
    end = time.perf_counter()
    return solution, val, (end-start)*1e6


if __name__ == "__main__":
    N = 5

    # CSP
    sol_bt, t_bt = evaluate_csp(N, inference=False)
    sol_bt_ac3, t_bt_ac3 = evaluate_csp(N, inference=True)

    # Local Search
    problem = NQueensProblem(N)
    sol_hc, val_hc, t_hc = evaluate_local(problem, hill_climbing)

    problem = NQueensProblem(N)
    sol_sa, val_sa, t_sa = evaluate_local(problem, simulated_annealing)

    # GA
    sol_ga, val_ga, t_ga = evaluate_ga(N)

    print("=== So sánh các phương pháp giải N-Queens ===")
    print(f"Backtracking         | Time: {t_bt:.2f} µs | Solution: {sol_bt}")
    print(f"Backtracking + AC3   | Time: {t_bt_ac3:.2f} µs | Solution: {sol_bt_ac3}")
    print(f"Hill Climbing        | Time: {t_hc:.2f} µs | Value: {val_hc} | State: {sol_hc}")
    print(f"Simulated Annealing  | Time: {t_sa:.2f} µs | Value: {val_sa} | State: {sol_sa}")
    print(f"Genetic Algorithm    | Time: {t_ga:.2f} µs | Value: {val_ga} | State: {sol_ga}")
