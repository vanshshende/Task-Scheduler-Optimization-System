# Algorithm Explanation

## Scheduling Approach

The project uses a Greedy Scheduling Strategy combined with a Priority Queue.

The main objective is to maximize the total score and profit while ensuring tasks meet their deadlines.

---

## Task Score Calculation

Each task receives a score:

Score = Priority × Profit

Example:

Priority = 8

Profit = 120

Score = 960

Tasks with higher scores are considered more important.

---

## Priority Queue (Heap)

A Max Heap Priority Queue is used to always retrieve the highest-scoring task first.

Operations:

* Insert Task → O(log n)
* Remove Highest Priority Task → O(log n)
* Peek Highest Priority Task → O(1)

This allows efficient task selection.

---

## Greedy Scheduling Algorithm

Steps:

1. Calculate task scores.
2. Insert all tasks into the Priority Queue.
3. Select the highest-scoring task.
4. Check if it can finish before its deadline.
5. If valid, schedule the task.
6. Otherwise, mark it as missed.
7. Repeat until all tasks are processed.

---

## Deadline Validation

For every task:

Finish Time = Start Time + Duration

Condition:

Finish Time ≤ Deadline

If true:

* Task is scheduled.

Otherwise:

* Task is added to the missed task list.

---

## Benefits

* Fast execution.
* Simple implementation.
* Suitable for medium-sized scheduling problems.
* Demonstrates practical use of Greedy Algorithms and Heaps.

## Limitations

* Does not always produce the globally optimal schedule.
* Single-resource scheduling only.
* Can be improved using Dynamic Programming or Constraint Programming.
