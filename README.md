# 🏆 Sports Tournament Ranking System

A menu-driven Sports Tournament Ranking System developed using **Python**. This project manages sports team statistics and automatically generates tournament rankings using **Heap Sort and Quick Sort algorithms**.

## 📌 Project Information

| Detail | Description |
|---|---|
| Project Name | Sports Tournament Ranking System |
| Project Number | 47 |
| Student Name | Tushar Kumar |
| Roll Number | 25EACCA110 |
| Branch | CSAI |
| Programming Language | Python |
| Project Type | Data Structures and Algorithms |

## 📖 Project Overview

The Sports Tournament Ranking System is a Python-based application designed to manage sports teams and calculate their tournament rankings.

Users can add teams, enter match statistics, calculate points automatically, and sort teams according to their performance.

The project demonstrates practical implementation of Python Lists, Dictionaries, Functions, Recursion, Heap Sort, and Quick Sort.

## ✨ Key Features

- Add new teams to the tournament.
- Enter wins, draws, and losses.
- Automatically calculate matches played.
- Automatically calculate tournament points.
- Store team goal difference.
- Prevent duplicate team entries.
- Display team statistics in tabular format.
- Sort teams using Heap Sort.
- Sort teams using Quick Sort.
- Interactive menu-driven terminal interface.
- Handle invalid user input.

## 🛠️ Technologies Used

- **Language:** Python 3
- **IDE:** Visual Studio Code
- **Data Structures:** Lists and Dictionaries
- **Algorithms:** Heap Sort and Quick Sort
- **Concepts:** Functions, Loops, Recursion, Conditional Statements and Exception Handling

## 🏅 Points Calculation

The system follows these tournament scoring rules:

| Match Result | Points |
|---|---:|
| Win | 3 |
| Draw | 1 |
| Loss | 0 |

**Formula:**

`Total Points = (Wins × 3) + Draws`

### Ranking Criteria

Teams are ranked according to the following priorities:

1. Highest total points.
2. Highest number of wins.
3. Highest goal difference.

## 📚 Algorithms Implemented

### 1. Heap Sort

Heap Sort is a comparison-based sorting algorithm that uses a Binary Heap data structure.

**Working:**
- Build a Max Heap.
- Compare parent and child elements.
- Swap elements to maintain the heap property.
- Extract elements and restore the heap.
- Reverse the result to display the highest-ranked team first.

**Time Complexity:**
- Best Case: O(n log n)
- Average Case: O(n log n)
- Worst Case: O(n log n)

### 2. Quick Sort

Quick Sort is a divide-and-conquer sorting algorithm.

**Working:**
- Select a pivot element.
- Partition the list around the pivot.
- Place better-ranked teams on the left.
- Recursively sort the left and right partitions.

**Time Complexity:**
- Best Case: O(n log n)
- Average Case: O(n log n)
- Worst Case: O(n²)

## 📂 Project Structure

```text
Sports-Tournament-Ranking-System/
│
├── main.py
│
└── README.md
```

## 💻 How to Run the Project

### Prerequisites

- Python 3 installed on your computer.
- Visual Studio Code.
- Python extension for VS Code (recommended).

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd Sports-Tournament-Ranking-System
```

### Step 3: Run the Python Program

```bash
python main.py
```

Alternatively, on Windows:

```bash
py main.py
```

## 🖥️ Application Menu

```text
=============================================
       SPORTS TOURNAMENT SYSTEM
=============================================
1. Add Team
2. Display Teams
3. Sort Using Heap Sort
4. Sort Using Quick Sort
5. Exit
=============================================
Enter your choice:
```

## 📊 Sample Output

```text
Enter your choice: 1

Enter team name: India
Enter number of wins: 4
Enter number of draws: 1
Enter number of losses: 0
Enter goal difference: 12

Team added successfully!

Enter your choice: 3

Ranking sorted successfully using Heap Sort!

                 SPORTS TOURNAMENT RANKING

Rank  Team       Played  Wins  Draws  Losses  Points
1     India      5       4     1      0       13
```

## 🎯 Learning Outcomes

Through this project, I learned:

- How to work with Python Lists and Dictionaries.
- How to implement Heap Sort and Quick Sort.
- How recursion works in sorting algorithms.
- How to calculate and compare team performance.
- How to use functions and loops.
- How to handle invalid inputs using exception handling.
- How to develop a menu-driven Python application.

## 🔮 Future Enhancements

- Add permanent data storage using file handling.
- Add team editing and deletion functionality.
- Support multiple sports tournaments.
- Generate tournament winner reports.
- Develop a graphical user interface.
- Add database integration.

## 📝 Conclusion

The Sports Tournament Ranking System demonstrates the practical application of Data Structures and Algorithms using Python.

It provides an easy way to manage sports teams, calculate tournament points, and generate rankings using Heap Sort and Quick Sort.

---

## 👨‍💻 Developer

**Tushar Kumar**

- Roll Number: 25EACCA110
- Branch: Computer Science and Artificial Intelligence
- Project Number: 47
- Project: Sports Tournament Ranking System

⭐ If you find this project useful, consider giving this repository a star!
