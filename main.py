import tkinter as tk
from tkinter import messagebox

APP_TITLE = "BudgieAuto"
DEMO_SIZE = "199 GB"

root = tk.Tk()
root.title(APP_TITLE)
root.geometry("560x360")
root.resizable(False, False)
root.configure(bg="#101827")

tk.Label(root, text="BudgieAuto", font=("Segoe UI", 26, "bold"),
         fg="#60a5fa", bg="#101827").pack(pady=(28, 8))
tk.Label(root, text="Windows 11 • Demo launcher",
         font=("Segoe UI", 11), fg="#cbd5e1", bg="#101827").pack()
tk.Label(root, text=f"Demo display: {DEMO_SIZE}",
         font=("Segoe UI", 18, "bold"), fg="white", bg="#1e293b",
         padx=22, pady=16).pack(pady=24)

notice = ("Independent demo only. It does not contain GTA VI, Rockstar files, "
          "or any game download. The 199 GB value is placeholder text.")
tk.Label(root, text=notice, wraplength=470, justify="center",
         font=("Segoe UI", 10), fg="#cbd5e1", bg="#101827").pack(pady=6)

def about():
    messagebox.showinfo("About BudgieAuto",
        "BudgieAuto demo v1.0\nNo game files are included or downloaded.")

tk.Button(root, text="About", command=about, font=("Segoe UI", 11),
          bg="#2563eb", fg="white", activebackground="#1d4ed8",
          relief="flat", padx=24, pady=9).pack(pady=18)
root.mainloop()
