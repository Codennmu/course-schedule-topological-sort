from solution import CourseScheduleSolver

solver = CourseScheduleSolver()

tests = [
    (2, [[1,0]]),
    (4, [[1,0],[2,0],[3,1],[3,2]]),
    (2, [[1,0],[0,1]])  # cycle case
]

for i, (n, prereq) in enumerate(tests):
    result = solver.find_order(n, prereq)
    print(f"Test {i+1}: {result}")
