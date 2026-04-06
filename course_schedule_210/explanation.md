# 📚 Course Schedule II (LeetCode 210)

## 📌 Problem
Given a number of courses and prerequisite pairs, return the order in which courses can be completed.

---

## 🧠 Intuition
This is a **Directed Graph problem**.

- Each course → node
- Each prerequisite → directed edge

We need to find a valid ordering → **Topological Sort**

---

## ⚙️ Approach (Kahn’s Algorithm)

1. Build adjacency list
2. Compute indegree for each node
3. Add all nodes with indegree 0 to queue
4. Process nodes and reduce indegree of neighbors
5. If all nodes processed → valid order
6. Otherwise → cycle exists

---

## 🔑 Key Concept

- Directed Acyclic Graph (DAG)
- Topological Sorting
- Cycle Detection

---

## ⏱ Complexity

Time Complexity: O(V + E)  
Space Complexity: O(V + E)

---

## 🎯 Learning Outcome

- Graph modeling
- Dependency resolution
- Real-world scheduling problems
