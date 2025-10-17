import tkinter as tk
import pygame as pg # instalar pygame usando pip install pygame

# Inicializando modulo de manejo de sonidos de pygame
pg.mixer.init()

# inicalizamos la aplicacion con un sonido de fondo en loop infinito
pg.mixer.music.load("musica.mp3")# carga el archivo
pg.mixer.music.set_volume(0.5)
pg.mixer.music.play()# lo reproduce

sonido_boton = pg.mixer.Sound('sonido_boton.mp3') # se carga un sonido de interfaz
sonido_boton.set_volume(0.5) # se maneja entre 0.0 y 1.0

def reproducir_audio():
    sonido_boton.play()

def detener_musica():
    pg.mixer.music.stop()

ventana = tk.Tk()
ventana.title("Reproductor de Audio")
ventana.geometry("300x200")

boton = tk.Button(ventana, text="▶ Reproducir", command=reproducir_audio)
boton.pack(pady=50)

ventana.mainloop()