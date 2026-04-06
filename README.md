# 📚 Course Schedule II — Topological Sort (LeetCode 210)

## 🚀 Overview

This project provides an efficient solution to the **Course Schedule II** problem using **Topological Sorting (Kahn’s Algorithm)**.

The problem models course dependencies as a **directed graph**, where the goal is to determine a valid order in which all courses can be completed.

---

## 🧠 Problem Statement

Given:

* `numCourses` → total number of courses
* `prerequisites` → list of dependency pairs

Return:

* A valid ordering of courses such that all prerequisites are satisfied
* Return an empty list if no such ordering exists (cycle detected)

---

## ⚙️ Approach — Kahn’s Algorithm

We use **Breadth-First Search (BFS)** for topological sorting:

1. Represent courses as a directed graph
2. Compute **indegree** (number of prerequisites) for each course
3. Add all courses with indegree = 0 to a queue
4. Process nodes:

   * Remove node from queue
   * Reduce indegree of neighbors
   * Add new indegree-0 nodes to queue
5. If all nodes are processed → valid order
6. Otherwise → cycle exists

---

## 🔑 Key Concepts

* Directed Acyclic Graph (DAG)
* Topological Sorting
* Cycle Detection
* Graph Traversal (BFS)

---

## ⏱ Complexity Analysis

* **Time Complexity:** O(V + E)
* **Space Complexity:** O(V + E)

Where:

* V = number of courses
* E = number of prerequisites

---

## 📁 Project Structure

```bash
course_schedule_210/
│
├── solution.py        # Main implementation
├── explanation.md    # Detailed explanation
├── test_cases.py     # Sample test cases
└── README.md         # Project documentation
```

---

## ▶️ How to Run

```bash
python solution.py
```

---

## 🧪 Run Test Cases

```bash
python test_cases.py
```

---

## 📌 Example

```python
numCourses = 4
prerequisites = [[1,0],[2,0],[3,1],[3,2]]

Output:
[0,1,2,3]
```

---

## 🎯 Learning Outcomes

* Understanding dependency resolution using graphs
* Implementing topological sorting
* Detecting cycles in directed graphs
* Applying BFS in non-traditional problems

---

## 🔮 Future Improvements

* DFS-based topological sort implementation
* Graph visualization (network diagrams)
* Interactive UI for course dependency simulation

---

## 👨‍💻 Author

**Saad Mazhar Khan**
AI Researcher | Deep Learning | Computer Vision

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub!
