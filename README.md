# FocusFlow Productivity Dashboard

FocusFlow is a student productivity project that combines task priorities, a focus timer, an energy check-in, and daily progress tracking in one responsive dashboard.

## Live demo

[Open the FocusFlow live demo](https://zaniyawill18-byte.github.io/zaniya-williams-dev/focusflow-demo/)

## Features

- Choose and update task priorities
- Start, pause, continue, and reset a focus timer
- Record an energy check-in
- Review completed and remaining tasks
- Track daily progress
- Use the dashboard on desktop and mobile screens

## Technologies

- Python
- Flask
- HTML
- CSS
- JavaScript

## Run the project on Windows

1. Download or clone this repository.
2. Open the repository in Visual Studio Code.
3. Open the terminal and enter the project folder:

```powershell
cd FocusFlow_Productivity_Dashboard
```

4. Create a virtual environment:

```powershell
py -m venv .venv
```

5. Install the required packages with the virtual environment's Python:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

6. Start the application:

```powershell
.\.venv\Scripts\python.exe app.py
```

7. Open `http://127.0.0.1:5000` in a browser.

## Run the test

```powershell
.\.venv\Scripts\python.exe -m pytest
```

## Project structure

- `app.py` starts the Flask application.
- `templates/` contains the page structure.
- `static/` contains the CSS and JavaScript.
- `tests/` contains the project test.
- `requirements.txt` lists the required Python packages.

## What I practiced

This project helped me practice defining interface behavior, organizing a responsive layout, integrating JavaScript interactions, testing application behavior, and refining a working prototype through iteration.

The dashboard uses demonstration data and does not save information after the page is refreshed.
