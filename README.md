# BudgieAuto

An independent Windows 11 demo launcher project.

> **Important:** This is not GTA VI and does not contain, download, or unlock Rockstar game files. The **199 GB** figure is placeholder display text only; no 199 GB game package is included.

## Build the app
Install Python 3.11+ and run:
`python -m pip install pyinstaller`
`pyinstaller --onefile --windowed --name BudgieAuto main.py`

## Build the installer
Install Inno Setup 6, build the app as above, then open `installer.iss` in Inno Setup and compile it. The installer output is `Output/BudgieAuto_Setup.exe`.

## Automatic Windows build
Open the repository's **Actions** tab and run **Build BudgieAuto for Windows**. Download the `BudgieAuto-Windows` artifact from the completed workflow run.

This project does not modify other games or system files. Only install software you trust.
