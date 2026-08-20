# 🐢 Turtle Race — Python

A fun and interactive **Turtle Race** game built with Python's `turtle` graphics library. The player predicts which colored turtle will win the race, while multiple turtles move forward at random speeds until one crosses the finish line.

This project demonstrates **Python fundamentals, object-oriented concepts, randomization, loops, user input, graphical programming, and event-driven interaction**.

---

## 📌 Project Overview

The program creates seven colored turtles and places them at different starting positions. The player selects a turtle color before the race begins.

During the race, each turtle moves forward by a randomly generated distance. The first turtle to cross the finish line is declared the winner.

The program then compares the winning turtle's color with the user's prediction and displays the result.

---

## ✨ Features

* 🐢 Seven racing turtles with different colors
* 🎯 User prediction before starting the race
* 🎲 Random movement for each turtle
* 🏁 Automatic winner detection
* 🏆 Displays whether the user won or lost
* 🎨 Custom graphical background
* 🖥️ Interactive Turtle graphics window
* ⚡ Fast turtle animation for a smooth race
* 🔄 Race continues until a turtle reaches the finish line

---

## 🛠️ Tech Stack

* **Language:** Python 3
* **Graphics Library:** Turtle
* **Randomization:** Python `random` module
* **IDE:** Visual Studio Code
* **Interface:** Graphical User Interface using Turtle Graphics

### Python Modules

```python
import random
from turtle import Turtle, Screen
```

---

## 🧠 Python Concepts Demonstrated

### 🐍 Python Fundamentals

* Variables
* Lists
* Strings
* Boolean values
* User input
* String methods
* Indexing
* Function calls

### 🔄 Control Flow

* `for` loops
* `while` loops
* `if` / `else` statements
* Nested conditional logic
* Loop termination using Boolean state

### 📚 Data Structures

The project uses lists to manage:

* Turtle colors
* Turtle starting coordinates
* Turtle objects

```python
colors = ["black", "violet", "indigo", "blue",
          "purple", "orange", "red"]

y_coordinates = [-150, -100, -50, 0, 50, 100, 150]
```

### 🎲 Randomization

The `random` module is used to make every race different.

```python
random.randint(0, 10)
```

Each turtle receives a random movement distance during every race cycle.

### 🧩 Object-Oriented Programming

The project uses Turtle objects:

```python
my_turtle = Turtle(shape="turtle")
```

Each turtle object has its own:

* Position
* Color
* Movement
* Speed
* Pen state

### 🖥️ Turtle Graphics

The project demonstrates:

* `Screen()`
* `setup()`
* `bgpic()`
* `textinput()`
* `Turtle()`
* `penup()`
* `goto()`
* `speed()`
* `forward()`
* `xcor()`
* `pencolor()`
* `exitonclick()`

### 🎯 User Interaction

The program uses:

```python
screen.textinput()
```

to collect the user's prediction before starting the race.

---

## 🔧 How It Works

The program follows this workflow:

```text
Start Program
      ↓
Create Turtle Screen
      ↓
Load Race Background
      ↓
Ask User for Prediction
      ↓
Create 7 Turtle Objects
      ↓
Assign Colors & Starting Positions
      ↓
Start Race
      ↓
Generate Random Movement
      ↓
Move Each Turtle
      ↓
Check Finish Line
      ↓
Identify Winner
      ↓
Compare Winner With User Guess
      ↓
Display Result
```

---

## 🏁 Race Logic

The race is controlled using a `while` loop:

```python
while start_race:
    for tut in turtle_list:
        tut.speed(0)
        tut.forward(random.randint(0, 10))

        if tut.xcor() > 280:
            start_race = False
```

Each turtle moves a random distance between **0 and 10 pixels** during each iteration.

When a turtle's x-coordinate exceeds `280`, the race stops and that turtle is declared the winner.

---

## 📂 Project Structure

```text
Turtle Race/
│
├── main.py
├── bg_1.png
└── README.md
```

### File Responsibilities

| File        | Purpose                                  |
| ----------- | ---------------------------------------- |
| `main.py`   | Contains the complete game logic         |
| `bg_1.png`  | Background image used for the race track |
| `README.md` | Project documentation                    |

---

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/VISHAL108-Mech/Turtle-Race.git
```

### 2. Navigate to the project

```bash
cd turtle-race
```

### 3. Make sure the background image is available

Keep `bg_1.png` in the **same directory as `main.py`**.

### 4. Run the program

```bash
python main.py
```

A Turtle graphics window will open and ask you to predict the winning turtle.

---

## 🎯 Learning Outcomes

Building this project helped me strengthen my understanding of:

* Python programming fundamentals
* Object-oriented programming concepts
* Turtle graphics
* Random number generation
* Lists and indexing
* Loops and conditional statements
* User input handling
* Boolean state management
* Object attributes and methods
* Graphical user interaction
* Building an interactive application from scratch

---

## 💼 Portfolio Highlights

This project demonstrates practical experience with:

* 🐍 **Python Programming**
* 🐢 **Turtle Graphics**
* 🎲 **Randomization**
* 🧱 **Object-Oriented Programming**
* 📚 **Lists & Data Structures**
* 🔄 **Loops & Iteration**
* 🎯 **Conditional Logic**
* ⌨️ **User Input Handling**
* 🖥️ **GUI-Based Interaction**
* 🧠 **Problem Solving**
* 🧩 **Game Logic**
* 🗂️ **Asset Management**
* 💻 **Visual Programming**

The project also demonstrates how Python's built-in modules can be combined with objects, loops, and user interaction to create a complete graphical application.

---

## 🔮 Future Improvements

* Add a visible finish-line graphic
* Add race countdown (`3... 2... 1... GO!`)
* Add multiple race rounds
* Add a leaderboard
* Track wins and losses
* Add different race tracks
* Allow users to choose the number of turtles
* Add sound effects
* Add turtle acceleration
* Improve the graphical interface
* Add a restart/replay button
* Store race statistics

---

## 📬 Contact

**Developer:** Vishal Yadav

**GitHub:** https://github.com/VISHAL108-Mech

**LinkedIn:** www.linkedin.com/in/vishal-yadav-2a91a7428

**Email:** vy4122000@gmail.com


---

## ⭐ Project Purpose

This project was created as part of my hands-on journey in **Python programming and software development**, with a focus on applying programming fundamentals to build an interactive graphical application.

---

## 📸 Screenshot

<img width="744" height="532" alt="Screenshot 2026-08-21 014444" src="https://github.com/user-attachments/assets/199190ac-b739-49de-9216-6065ae6aeab6" />   <img width="759" height="544" alt="Screenshot 2026-08-21 014544" src="https://github.com/user-attachments/assets/e65581b6-37c0-428d-b261-9811557a5e8e" />



---

### 🏷️ Topics

`#Python` `#PythonProject` `#TurtleGraphics` `#PythonProgramming` `#Programming` `#OOP` `#ObjectOrientedProgramming` `#Randomization` `#GameDevelopment` `#GUI` `#Loops` `#Lists` `#ProblemSolving` `#GitHub` `#Portfolio`
