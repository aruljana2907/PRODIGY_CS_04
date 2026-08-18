# PRODIGY_CS_04 - Keystroke Monitor

## Overview

This project is Task-04 of the Prodigy InfoTech Cyber Security Internship.

The project demonstrates the concept of keystroke monitoring using Python and Tkinter in a controlled and user-visible environment.

Unlike a system-wide keylogger, this application only processes keyboard events entered inside its own text box. It does not monitor or capture keystrokes from other applications.

## Author

**Janani A.**

Cyber Security Student

## Features

* User-visible graphical interface
* Monitors keyboard events inside the application
* Displays the number of keystrokes
* Shows individual keys detected
* Supports special keys such as Enter, Backspace, and Space
* Provides a Clear button to remove the current data
* Does not run in the background
* Does not capture keystrokes from other applications

## Technologies Used

* Python
* Tkinter
* Object-Oriented Programming

## How It Works

The application creates a Tkinter window containing a text input area.

Whenever the user presses a key while the text area is active, the application:

1. Detects the keyboard event.
2. Increments the keystroke counter.
3. Identifies the pressed key.
4. Displays the key in the keystroke log.

The application remains restricted to its own interface.

## How to Run

Clone the repository:

```bash
git clone <your-repository-url>
```

Navigate to the project directory:

```bash
cd PRODIGY_CS_04
```

Run the program:

```bash
python keystroke_monitor.py
```

## Example

When the user types test text inside the application, the interface displays:

```text
Keystrokes: 15

Keystroke Log
Key 1: C
Key 2: y
Key 3: b
Key 4: e
...
```

The counter and log can be cleared using the **Clear** button.

## Security and Ethical Considerations

Keystroke monitoring technology can have legitimate cybersecurity applications, such as security research and controlled testing. However, unauthorized keylogging can violate privacy and may capture sensitive information such as passwords and personal communications.

This project is intentionally designed as a safe educational demonstration.

It:

* Only monitors keystrokes entered inside its own application.
* Does not monitor other applications.
* Does not operate secretly or in the background.
* Does not transmit keystrokes over a network.
* Does not save keystrokes to a permanent file.

Users should only test the application with non-sensitive sample data and should never use it to monitor another person's activity without appropriate authorization.

## Learning Outcomes

Through this project, I gained practical experience with:

* Python event handling
* Tkinter GUI development
* Keyboard event processing
* Object-oriented programming
* Basic cybersecurity and privacy considerations
* Ethical considerations surrounding keylogging technology

## Internship Details

**Organization:** Prodigy InfoTech
**Domain:** Cyber Security
**Task:** Task-04 - Keystroke Monitor
