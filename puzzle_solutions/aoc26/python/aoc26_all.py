from q01 import solve_problem as q1
from q02 import solve_problem as q2
from q03 import solve_problem as q3
from q04 import solve_problem as q4
from q05 import solve_problem as q5
from q06 import solve_problem as q6
from q07 import solve_problem as q7
from q08 import solve_problem as q8
from q11 import solve_problem as q11
# from puzzle_solutions.aoc26.python.q08_bad import solve_problem as q8

def solve_all(test_flag: bool=False) -> None:
    all_runtimes = []
    for day, func in enumerate([
        q1, q2, q3, q4, q5, q6, q7, q8, q11
    ]):
        print(f"Day {day+1}")
        all_runtimes.append(func(test_flag))

    print(f"Total runtime for all problems: {sum(all_runtimes)}")
    # As of day 7: 1.1 seconds for all days
    # As of day 8: 4.07 seconds for all days

if __name__ == "__main__":
    solve_all(test_flag=False)