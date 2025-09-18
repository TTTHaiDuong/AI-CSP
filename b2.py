import b1
from b1 import build_csp, print_board
from simpleai.search import backtrack
import time


def evaluate(problem, strategy_name, **kwargs):
    b1.constraint_calls = 0

    start = time.perf_counter()
    solution = backtrack(problem, **kwargs)
    end = time.perf_counter()
    elapsed = end - start
    return {
        "strategy": strategy_name,
        "solution": solution,
        "time": elapsed,
        "constraint_calls": b1.constraint_call
    }


if __name__ == "__main__":
    problem =  build_csp(5)

    results = []
    results.append(evaluate(problem, "Default"))
    results.append(evaluate(problem, "MRV", variable_heuristic='mrv'))
    results.append(evaluate(problem, "LCV", value_heuristic='lcv'))
    results.append(evaluate(problem, "MRV+LCV", variable_heuristic='mrv', value_heuristic='lcv'))
    
    print("=== So sánh hiệu suất các chiến lược CSP ===")
    print(f"{'Chiến lược':20s} | {'Time (µs)':>10s} | {'Constraint calls':>17s} | Solution")
    print("-" * 70)

    for r in results:
        sol = list(r['solution'].values()) if r['solution'] else None
        print(f"{r['strategy']:20s} | {r['time']* 1e6:10.0f} | {r['constraint_calls']:17d} | {sol}")
    
    print()
    print_board(results[0]["solution"])
