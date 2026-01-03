# 🧮 Math Quiz Application (Tkinter)

## 📌 Project Overview

This project is a **simple Math Quiz desktop application** built using **Python and Tkinter**. The application generates random addition questions and allows the user to enter an answer. It then checks whether the answer is correct or incorrect.

This project is ideal for:

* Beginners learning **Python GUI (Tkinter)**
* Understanding **StringVar, Entry, Button callbacks**
* Practicing **basic logic and event handling**

---

## ⚙️ Features

* Randomly generates two numbers (1–20)
* Displays an addition question
* Takes user input through an Entry widget
* Validates the answer on button click
* Prints result in the console

---

## 🛠️ Technologies Used

* **Python 3**
* **Tkinter** (GUI library)
* **random** module

---

## 📂 Project Structure

```
math_quiz.py
```

---

## ▶️ How to Run the Project

1. Make sure Python is installed (Python 3.x recommended)
2. Save the file as `math_quiz.py`
3. Run the program using:

   ```bash
   python math_quiz.py
   ```

---

## 🧠 How It Works

* Two random numbers are generated using `randint()`
* The correct answer is calculated internally
* User input is captured using `StringVar()`
* On clicking **Submit**, the `check()` function compares input with the correct answer

---

## ✅ Sample Logic (Core Comparison)

```python
if int(givenAnswer.get()) == ans:
    print("Your Answer is Correct.")
else:
    print("Your Answer is Incorrect.")
```

---

## 🚀 Future Enhancements

* Show result using message boxes instead of console
* Add score counter
* Include subtraction, multiplication, and division
* Add multiple questions with timer

---

## 📚 Learning Outcomes

* Understanding Tkinter widgets
* Using `StringVar` with `Entry`
* Handling button events
* Writing clean beginner-level Python GUI code

---

## 👤 Author

**Piyush Pattanayak**

---

## 📜 License

This project is open-source and free to use for learning purposes.
