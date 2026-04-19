# MediCheck - Smart Symptom Checker

## Overview
MediCheck is a Python-based symptom checker that simulates a basic healthcare assistant. The application allows users to input symptoms and receive a list of possible medical conditions based on a rule-based matching system.

This project demonstrates how core programming concepts can be applied to solve a real-world problem in the healthcare domain.

---

## Features
- Symptom-based condition detection
- Confidence percentage for each condition
- Chatbot-style command-line interaction
- Graphical User Interface (GUI) using Tkinter ()
- Smart symptom suggestions (handles typos)
- External JSON dataset for scalability
- Medical disclaimer for responsible usage

---

## Technologies Used
- Python
- Tkinter (GUI)
- JSON

---

## Project Structure

```
MediCheck/
│── main.py   # CLI-based chatbot version
│── gui.py    # GUI-based application
│── conditions.json 
│── README.md
```

---

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/nandita-rajesh/MediCheck
cd MediCheck
```

### 2. Install dependencies (for GUI)
```bash
sudo apt install python3-tk
```

### 3. Run CLI version
```bash
python3 main.py
```

### 4. Run GUI version
```bash
python3 gui.py
```
