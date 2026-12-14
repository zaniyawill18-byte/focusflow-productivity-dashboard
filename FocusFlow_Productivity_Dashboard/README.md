# FocusFlow

FocusFlow is a student Flask project that combines a task checklist, a focus timer, an energy check-in, and a progress summary on one page. I built it to practice connecting small JavaScript interactions to a clear interface.

## Live demo

[Open the interactive FocusFlow demo](https://zaniyawill18-byte.github.io/zaniya-williams-dev/focusflow-demo/)

## What the project does

- Updates task totals when a checkbox changes
- Calculates completed and remaining tasks
- Shows daily progress as a percentage
- Starts, pauses, continues, and resets a 25-minute timer
- Changes the energy suggestion when a level is selected
- Adjusts the layout for smaller screens

## Tools used

- Python
- Flask
- HTML
- CSS
- JavaScript

## Run the project on Windows

1. Download or clone this project.
2. Open the project folder in Visual Studio Code.
3. Open the terminal in Visual Studio Code.
4. Create a virtual environment:

```powershell
py -m venv .venv
```

5. Turn on the virtual environment:

```powershell
.venv\Scripts\activate
```

6. Install the project packages:

```powershell
py -m pip install -r requirements.txt
```

7. Start the app:

```powershell
py app.py
```

8. Open `http://127.0.0.1:5000` in a browser.

## Run the test

```powershell
py -m pytest
```

## What I learned

This project helped me practice Flask routes, DOM selection, event listeners, intervals, conditionals, and updating text and styles with JavaScript. The app does not save information after the page is refreshed.
