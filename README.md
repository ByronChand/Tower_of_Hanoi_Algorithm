## Tower of Hanoi Solver

### 📌 What Is the Tower of Hanoi?

The **Tower of Hanoi** is a classic mathematical and puzzle game involving **three rods** and **n disks** of different sizes. The game starts with all disks stacked on *the first rod* in descending size order — the largest disk at the bottom and the smallest on top. ([Wikipedia][1])

**Goal:** Move all disks from the starting rod to the destination rod, **following these rules**:

1. You can only move **one disk at a time**. ([Wikipedia][1])
2. You can only move the **top-most disk** of a stack. ([Wikipedia][1])
3. You **cannot place a larger disk on top of a smaller disk**. ([Wikipedia][1])

The puzzle has a well-known optimal solution:

> For `n` disks, the smallest number of moves needed is **2ⁿ − 1**. ([Encyclopedia Britannica][2])

---

## 🧠 How the Puzzle Works

Below is an animation that visualizes the moves for a 3-disk Tower of Hanoi:

![Image](https://miro.medium.com/1%2AqMZVgYekRZ6Wgalu6w1jkA.gif)

![Image](https://upload.wikimedia.org/wikipedia/commons/6/60/Tower_of_Hanoi_4.gif)

![Image](https://i.ytimg.com/vi/rf6uf3jNjbo/maxresdefault.jpg)

![Image](https://www.tutorialspoint.com/data_structures_algorithms/images/tower_of_hanoi.gif)

This GIF shows how disks move one by one from the left rod to the right rod, using the middle rod as a temporary holding place, **without ever placing a larger disk on a smaller one**.

---

## 🧩 What Your Code Does

Your Python code implements a solver for this exact puzzle! It:

### 📌 1. Sets Up Three Rods

* `rod_a` starts with all `n` disks (largest at the bottom → smallest at the top).
* `rod_b` and `rod_c` start empty.

For example, if `n = 3`, then:

```
rod_a = [3, 2, 1]  # 3 = largest disk, 1 = smallest
rod_b = []
rod_c = []
```

### 📌 2. Records Each Configuration

Your code stores **every move** — including the initial starting position — as text lines like:

```
[3, 2, 1] [] []
[3, 2] [] [1]
...
```

This matches the **expected output format** for the lab assignment.

### 📌 3. Uses Recursion to Solve the Puzzle

The heart of the logic is the `move_disks()` function, which works like this:

👇 **If there’s just 1 disk** (`num == 1`):

* Move it directly from the `source` rod to the `target` rod.
* Record the new state.

👇 **If there are multiple disks**:

1. **Move the top `num−1` disks** from the `source` rod to the `auxiliary` rod — this empties the way for the largest disk.
2. **Move the largest disk** from the `source` rod to the `target` rod.
3. **Move the `num−1` disks** from the `auxiliary` rod to the `target` rod.

This works because each recursive call breaks the problem into smaller, manageable pieces (i.e., solving the puzzle for fewer disks). It ensures that all rules are followed and the minimum number of moves is used.

---

## 🧾 Example Output for `hanoi_solver(3)`

When you run:

```python
print(hanoi_solver(3))
```

It should output something like:

```
[3, 2, 1] [] []
[3, 2] [] [1]
[3] [2] [1]
[3] [2, 1] []
[] [2, 1] [3]
[1] [2] [3]
[1] [] [3, 2]
[] [] [3, 2, 1]
```

Each line shows the contents of the three rods **after each move**.

---

## 🧠 How the Recursive Algorithm Solves It

The idea behind recursion here is:

* **Base case:** moving a single disk is trivial.
* **Recursive case:** solve a larger problem by solving a smaller version of the same problem.

The pattern of moves for `n` disks follows this rule:

```
T(n) = T(n−1) + 1 + T(n−1)
```

This leads directly to the known formula **2ⁿ − 1** moves. ([Encyclopedia Britannica][2])

---

## 🧑‍💻 Why This Is Useful

The Tower of Hanoi puzzle is often used in computer science classes because:

* It demonstrates how **recursion works** — functions calling themselves to break down complex problems. ([Wikipedia][1])
* It shows how mathematical patterns arise in algorithms (like the exponential growth of moves) — a key concept in algorithm analysis. ([Encyclopedia Britannica][2])
* It reinforces the importance of **problem decomposition** — solving big tasks by solving smaller ones first.