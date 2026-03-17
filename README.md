# 🎯 Number Guessing Game (Python)

A simple **command-line number guessing game** built using Python.  
The program randomly selects a number between **1 and 100**, and the player must guess it within **7 attempts**.

---

## 📌 Features

- 🎲 Random number generation between **1 and 100**
- 🔢 User input with validation
- ⏳ Limited **7 attempts**
- 📉 Hint system:
  - Tells if the guess is **too high** or **too low**
  - Bonus hint when the guess is **very close (within 5 numbers)**
- 🔁 Option to **play again**
- 💻 Simple **CLI based gameplay**

---

## 🛠️ Technologies Used

- **Python 3**
- Built-in Python libraries:
  - `random`

---

## 📂 Project Structure

```
number-guessing-game/
│
├── guessing_game.py
└── README.md
```

---

## ▶️ How to Run

1. Make sure **Python 3** is installed.

2. Clone this repository:

```
git clone https://github.com/pallavi-676/number-guessing-game.git
```

3. Navigate to the project folder:

```
cd number-guessing-game
```

4. Run the program:

```
python number_guessing_game.py
```

---

## 🎮 How to Play

1. The computer chooses a **random number between 1 and 100**.
2. You get **7 attempts** to guess it.
3. After each guess, the program will tell you:
   - If your guess is **too high**
   - If your guess is **too low**
4. If your guess is **within 5 numbers**, you get a **bonus hint**.
5. Guess correctly before attempts run out to **win the game**!

---

## 📸 Example Gameplay

```
Welcome to the Number Guessing Game!

I'm thinking of a number between 1 and 100.
You have 7 attempts to guess it.

Attempt 1/7 - Enter your guess: 50
Hint: Your guess is too low.

Attempt 2/7 - Enter your guess: 75
Hint: Your guess is too high.

Attempt 3/7 - Enter your guess: 63
Bonus Hint: You are very close! (within 5)

Congratulations! You guessed the number!
```

---

## 💡 Future Improvements

- Add **difficulty levels**
- Create a **GUI version using Tkinter or CustomTkinter**
- Add a **score system**
- Store **high scores**

---

## 👩‍💻 Author

**Pallavi Sarovar**


---

⭐ If you like this project, consider giving it a **star** on GitHub!
