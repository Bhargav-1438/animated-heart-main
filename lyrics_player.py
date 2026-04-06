import time
import sys
import threading
import pygame

# Initialize colors (ANSI escape codes)
RED = '\033[91m'
RESET = '\033[0m'

# ❤️ ASCII heart animation frames
hearts = [
    """
     .:::.   .:::.
    :::::::.:::::::
    :::::::::::::::
    ':::::::::::::'
      ':::::::::'
        ':::::'
          ':'
    """,
    """
      .:::.   .:::.
     :::::::.:::::::
     :::::::::::::::
     ':::::::::::::'
       ':::::::::'
         ':::::'
           ':'
    """,
    """
       .:::.   .:::.
      :::::::.:::::::
      :::::::::::::::
      ':::::::::::::'
        ':::::::::'
          ':::::'
            ':'
    """
]

# Lyrics as (line, pause_duration)
lyrics = [
    ("Pagale navaipuki nadiche kalavaa", 2.5),
    ("Padutoo egire Alavaa…", 4.4),
    ("Manase ninnu choodani okkate godava", 2.7),
    ("Kannule ippude chadivaa…", 3.6),
    ("Venta vacchaave..",1.0),
    ("vembadinchaave", 2.7),
    ("Oopiraalle maaraave nede neeve…", 3.8),
    ("Nammi teeraale.. kala kaade", 2.7),
    ("Peruke nennunnale praanam neede…", 5.),
    ("Evarevvarani vetikinaa…", 3.0),
    ("Kanulaki tanu dorikeenaa…", 3.0),
    ("Marichaanika deninaaina…", 3.0),
    ("Nee valana…", 7.0)
]

# 🎵 Background music thread
def play_music():
    pygame.init()
    pygame.mixer.init()
    pygame.mixer.music.load("D:\lyrics_love\prema_clip.mp3")  # Make sure it's trimmed and ready
    pygame.mixer.music.play()

# ❤️ Show animated hearts
def show_hearts():
    for frame in hearts + hearts[::-1]:  # Forward and reverse for loop effect
        sys.stdout.write("\033[2J\033[H")  # Clear terminal
        print(RED + frame + RESET)
        time.sleep(0.5)

# 🔴 Typewriter lyrics animation
def animate_lyrics():
    for line, pause in lyrics:
        for char in line:
            sys.stdout.write(RED + char + RESET)
            sys.stdout.flush()
            time.sleep(0.045)
        print()
        time.sleep(pause)

# 🧠 Main
def main():
    show_hearts()
    threading.Thread(target=play_music, daemon=True).start()
    animate_lyrics()

if __name__ == "__main__":
    main()
