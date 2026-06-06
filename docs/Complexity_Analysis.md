# Complexity Analysis

## Time Complexity

### Task Loading

Loading tasks from JSON:

Time Complexity: O(n)

Where n is the number of tasks.

---

### Sorting Tasks

Sorting by score:

Time Complexity: O(n log n)

Python uses Timsort internally.

---

### Priority Queue Operations

Insertion:

O(log n)

Removal:

O(log n)

Peek:

O(1)

---

### Scheduling Process

Each task is inserted and removed once.

Time Complexity:

O(n log n)

---

### Report Generation

Generating reports and CSV files:

O(n)

---

## Overall Time Complexity

Dominant Operation:

Priority Queue Scheduling

Overall Complexity:

O(n log n)

---

## Space Complexity

### Task Storage

O(n)

### Priority Queue

O(n)

### Reports and Timeline

O(n)

---

## Overall Space Complexity

O(n)

---

## Summary Table

| Operation         | Complexity |
| ----------------- | ---------- |
| Load Tasks        | O(n)       |
| Sort Tasks        | O(n log n) |
| Heap Insert       | O(log n)   |
| Heap Remove       | O(log n)   |
| Scheduling        | O(n log n) |
| Report Generation | O(n)       |
| Overall           | O(n log n) |
