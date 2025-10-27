import tkinter as tk

# --- TEXTE INTRO ---

def afficher_intro(root, frame_ennemis):
    """Affiche la page d'introduction avec le texte et la porte."""
    global frame_intro  # pour que la frame soit accessible ailleurs

    # Création de la frame d'intro
    frame_intro = tk.Frame(root, bg="black")
    frame_intro.pack(fill="both", expand=True)

    # Texte
    texte_intro = """Dans un monde où les donjons regorgent de créatures étranges et rares, Senshi, un héro un peu… particulier, s’apprête à partir à l’aventure.

Senshi a une passion bien définie : la cuisine.

Tandis que d’autres aventurières et aventuriers remplissent leurs sacs de potions et de vivres, Senshi préfère chasser les monstres pour en faire de succulentes recettes.
Aujourd’hui, il se tient devant l’entrée d’un donjon réputé pour ses monstres rares et dangereux.
Armé de ses ustensiles, de son épée et d’un appétit sans limite, Senshi s’apprête à relever un défi où courage et gourmandise devront faire bon ménage.

Prêt·e à entrer ? Cliques sur la porte... """

    label_intro = tk.Label(
        frame_intro,
        text=texte_intro,
        font=("Britannic Bold", 16),
        fg="white",
        bg="black",
        justify="center",
        wraplength=900
    )
    label_intro.pack(pady=50)

    # Image de la porte
    path_img = tk.PhotoImage(file="C:/Users/sacha/Desktop/P-C/Python/Openclassroom/Portofolio/Jeux_dj/img/porte_dj.png")

    # Bouton sur l'image
    btn_porte = tk.Button(
        frame_intro,
        image=path_img,
        bg="black",
        activebackground="black",
        borderwidth=0,
        command=lambda: click_porte(frame_intro, frame_ennemis)
    )
    btn_porte.img = path_img  # garder la référence
    btn_porte.pack(pady=0)


def click_porte(frame_intro, frame_ennemis):
    """Cache la page d'intro et affiche la page des ennemis."""
    frame_intro.pack_forget()
    frame_ennemis.pack(fill="both", expand=True)


# --- PAGE 2 : ENNEMIS ---

def page_2_ennemis(root):
    """Crée et retourne la page 2 : la galerie d’ennemis."""
    frame_ennemis = tk.Frame(root, bg="black")

    # --- Titre centré ---
    label_titre = tk.Label(
        frame_ennemis,
        text="Ennemis du donjon",
        font=("Britannic Bold", 35),
        fg="white",
        bg="black"
    )
    label_titre.grid(row=0, column=0, sticky="n", pady=30)

    # Configuration de la grille pour centrer horizontalement
    frame_ennemis.grid_columnconfigure(0, weight=1)
    frame_ennemis.grid_rowconfigure(1, weight=1)  # la rangée des images peut s'étirer verticalement

    # --- Frame contenant toutes les images ---
    frame_images = tk.Frame(frame_ennemis, bg="black")
    frame_images.grid(row=1, column=0, sticky="nsew")

    # Chemins des images
    images_ennemis = [
        "C:/Users/sacha/Desktop/P-C/Python/Openclassroom/Portofolio/Jeux_dj/img/araignee.png",
        "C:/Users/sacha/Desktop/P-C/Python/Openclassroom/Portofolio/Jeux_dj/img/monstre.png",
        "C:/Users/sacha/Desktop/P-C/Python/Openclassroom/Portofolio/Jeux_dj/img/mer.png",
    ]

    img_refs = []

    # --- Boucle pour afficher chaque image + encadré rouge ---
    for chemin in images_ennemis:
        # Frame dédiée à chaque image + barre rouge
        frame_img = tk.Frame(frame_images, bg="black")
        frame_img.pack(side="left", padx=30, pady=20, expand=True)

        # Image
        img = tk.PhotoImage(file=chemin)
        img_refs.append(img)
        label_img = tk.Label(frame_img, image=img, bg="black")
        label_img.pack()

        # Encadré rouge sous l'image
        encadre = tk.Frame(frame_img, bg="black")
        encadre.pack(pady=(5,0))
        
        label_pv = tk.Label(
                encadre, 
                text="30 PV", 
                fg="white", 
                font=("Britannic bold", 10), 
                bg="red", 
                width=10, 
                height=1)
        label_pv.pack()

    # Stocker les références pour éviter la suppression
    frame_ennemis.img_refs = img_refs

    return frame_ennemis
