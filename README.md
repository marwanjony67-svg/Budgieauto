# BudgieAuto

An independent Windows demo project with a Python desktop app and a native C++ companion.

> **Important:** This is not GTA VI and does not contain, download, or unlock Rockstar game files. The **199 GB** figure is placeholder display text only; no 199 GB game package is included.

## Python app

Install Python 3.11+ and run:

`python -m pip install pyinstaller`
`pyinstaller --onefile --windowed --name BudgieAuto main.py`

## Native C++ demo

The C++ companion is in `cpp/` and uses CMake with C++17.

```powershell
cmake -S cpp -B build/cpp
cmake --build build/cpp --config Release
```

The executable is created under `build/cpp/Release/` on Visual Studio generators.

## Build the installer

Install Inno Setup 6, build the Python app as above, then open `installer.iss` in Inno Setup and compile it. The installer output is `Output/BudgieAuto_Setup.exe`.

## Automatic Windows build

Open the repository's **Actions** tab and run **Build BudgieAuto for Windows**. Download the `BudgieAuto-Windows` artifact from the completed workflow run. It contains the Python app, C++ demo executable, and installer when the workflow succeeds.

This project does not modify other games or system files. Only install software you trust.
