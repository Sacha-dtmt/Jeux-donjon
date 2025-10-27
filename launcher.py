import tkinter as tk
from interface import afficher_intro, page_2_ennemis


# --- Création de la fenêtre principale ---
root = tk.Tk()
root.title("Donjon et glouton")
root.geometry("1000x800")
root.configure(bg="black")

# --- Création de la page ennemis ---
frame_ennemis = page_2_ennemis(root)

# --- Lancement de la page d'intro ---
afficher_intro(root, frame_ennemis)

# --- Boucle principale ---
root.mainloop()
