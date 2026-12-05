# 🔐 Password Generator Using Python

## About the Project

A simple and interactive **Password Generator** developed using Python. This project allows users to generate random passwords with customizable length and character combinations through a terminal-based interface.

Users can generate multiple passwords, check their estimated strength, and view their password generation history during the current session.

## Features

- Generate random passwords.
- Customize password length (4–128 characters).
- Include uppercase letters (A–Z).
- Include lowercase letters (a–z).
- Include numbers (0–9).
- Include special characters (!@#$%^&*).
- Generate multiple passwords at once (1–20).
- Check password strength (Weak, Medium, Strong).
- Maintain password generation history during the session.
- Handle invalid inputs using exception handling.
- Interactive menu to generate passwords, view history, or exit.

## Technologies Used

- **Programming Language:** Python 3
- **Modules:**
  - `random` – Random character selection.
  - `string` – Accessing letters, digits, and special characters.

## Project Structure

```text
Password-Generator/
│
├── Password_Generator.py
└── README.md
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Adiz24/Password-Generator.git
```

### 2. Navigate to the Project Folder

```bash
cd Password-Generator
```

### 3. Run the Program

```bash
python Password_Generator.py
```

**Requirements:** Python 3.x. No external libraries are required.

## How to Use

After running the program, you will see three options:

1. Generate Password
2. View Password History
3. Exit

### Generate Password

- Enter your desired password length (4–128).
- Select the character types you want to include.
- Choose the number of passwords to generate (1–20).
- View the generated passwords and their estimated strength.

### View Password History

View all passwords generated during the current program session.

### Exit

Exit the Password Generator application.

## Password Strength Checking

The application evaluates password strength using a scoring system based on five conditions:

- Presence of lowercase letters.
- Presence of uppercase letters.
- Presence of numbers.
- Presence of special characters.
- Password length of at least 12 characters.

Each satisfied condition adds one point to the total score.

| Score | Strength |
|---|---|
| 0–2 | Weak |
| 3 | Medium |
| 4–5 | Strong |

## Sample Output

```text
================================
       PASSWORD GENERATOR
================================

1. Generate Password
2. View Password History
3. Exit

Enter your choice: 1

Enter password length (4-128): 16

Select character types:

Include Uppercase? (y/n): y
Include Lowercase? (y/n): y
Include Numbers? (y/n): y
Include Symbols? (y/n): y

How many passwords to generate? 2

======= GENERATED PASSWORDS =======

Password 1: A7@kLm#92pQ$xR4z
Strength: Strong

Password 2: B8!nTy@51mK#pW3q
Strength: Strong

===================================
```

*Note: Sample passwords are illustrative. Actual output will vary each time.*

## What I Learned

Through this project, I gained practical experience in:

- Creating reusable functions for password generation and strength checking.
- Using Python's `random` and `string` modules to generate passwords.
- Combining different character sets based on user preferences.
- Implementing a scoring system to classify passwords as Weak, Medium, or Strong.
- Using `any()` to check character conditions.
- Managing generated passwords using lists.
- Using `enumerate()` to display password history with numbering.
- Implementing input validation and exception handling using try-except.
- Building an interactive menu-driven command-line application.

## Future Improvements

- Implement cryptographically secure password generation using Python's `secrets` module.
- Add a copy-to-clipboard feature.
- Save password history to a file.
- Develop a graphical user interface (GUI).
- Improve password strength analysis.

## Security Disclaimer

This project currently uses Python's `random` module for educational purposes.

The generated passwords are intended for learning and demonstration, not for protecting sensitive accounts. Python's `random` module is not cryptographically secure.

For real-world password generation, use a cryptographically secure random generator such as Python's `secrets` module.

Password history is maintained only during the current program session and is not permanently stored.

## Author

**Aditya Gupta**
