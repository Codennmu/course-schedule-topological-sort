from collections import defaultdict, deque

class CourseScheduleSolver:
    def find_order(self, numCourses, prerequisites):
        graph = defaultdict(list)
        indegree = [0] * numCourses

        # Build graph
        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1

        # Queue for courses with no prerequisites
        queue = deque([i for i in range(numCourses) if indegree[i] == 0])
        order = []

        while queue:
            node = queue.popleft()
            order.append(node)

            for neighbor in graph[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # If not all courses processed → cycle exists
        return order if len(order) == numCourses else []


if __name__ == "__main__":
    solver = CourseScheduleSolver()

    numCourses = 4
    prerequisites = [[1,0],[2,0],[3,1],[3,2]]

    result = solver.find_order(numCourses, prerequisites)
    print("Course Order:", result)
