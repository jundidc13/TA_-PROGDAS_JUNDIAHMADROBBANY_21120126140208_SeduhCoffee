"""
main.py  --  titik masuk program "Seduh Coffee".  Jalankan:  python main.py
"""
import tkinter as tk
from gui import AplikasiBarista


def main():
    root = tk.Tk()
    AplikasiBarista(root)
    root.mainloop()


if __name__ == "__main__":
    main()
