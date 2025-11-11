import os
from dotenv import load_dotenv
from gtts import gTTS
import playsound
import wikipedia
import threading
import pygame 
from pathlib import Path
from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage
from tkinter import scrolledtext
import tkinter as tk
import json
import requests

OUTPUT_PATH = Path(__file__).parent
print(OUTPUT_PATH)
ASSETS_PATH = str(OUTPUT_PATH)+("/assets/frame0") #Path(r"/assets/frame0")

def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)


#Load environment variables from .env file
load_dotenv()

speaking = False  # Global flag to control speaking
pygame.mixer.init()  # Initialize pygame mixer
unwantedchar=['=',',','-','+','*']
# Function to convert text to speech using gTTS
def speak(text):
    global speaking
    try:
        speaking = True
        # Sanitize the text by replacing '=' with a space or removing it
        text = text.replace("=", " ")  # Replace '=' with a space
        #text = text.replace("=", "")  # Remove '='
        tts = gTTS(text=text, lang='en', slow=False)
        filename = "temp_speech.mp3"
        tts.save(filename)
        pygame.mixer.music.load(filename)  # Load with pygame
        pygame.mixer.music.play()
        #playsound.playsound(filename) #Remove playsound
        os.remove(filename)  # Remove the temporary file
    except Exception as e:
        print(f"Error during speech synthesis: {e}")
    finally:
        speaking = False

# Function to get Wikipedia summary
def get_wiki_summary(query, sentences=4):
    try:
        result = wikipedia.summary(query, sentences=sentences)
        # Sanitize the result by replacing '=' with a space or removing it
        if unwantedchar in result:
            result = result.replace(unwantedchar, " ")
        result = result.replace("=", " ")  # Replace '=' with a space
        #result = result.replace("=", "")  # Remove '='
        return result
    except wikipedia.exceptions.PageError:
        return "Sorry, I couldn't find a Wikipedia page for that."
    except wikipedia.exceptions.DisambiguationError as e:
        return f"There are multiple pages for that query. Please be more specific. Options include: {e.options}"


window = Tk()


window.geometry("1043x844")
window.configure(bg = "#FFFFFF")


def fun():
    global speaking
    query = entry.get()
    
    if query.lower() == "exit":
        speak("Goodbye!")
        window.destroy()    
    elif speaking:
        print("Already speaking, please wait.")
    else:
        response = get_wiki_summary(query)
        threading.Thread(target=speak, args=(response,)).start()  # Run speak in a thread
        label=tk.Label(window, text=response, wraplength=800, justify="left", bg="#D9D9D9", font=("Inter", 12))
        label.place(x=243.07237243652344, y=341.0, width=1010, height=1044)
        label.config(bg="#D9D9D9")
        label.config(fg="black")
        label.config(font=("Inter", 12))
        label.config(wraplength=800)
        label.config(justify="left")
        label.config(anchor="nw")
        label.config(relief="flat")
        label.config(highlightthickness=0)
        label.config(borderwidth=0)
        label.config(highlightbackground="#D9D9D9")
    



def break_fun():
    global speaking
    speaking = False
    pygame.mixer.music.stop()  # Stop the music
    
    speak("Okay, I'll stop. Ask me something else.") #Removed speak function

# Main function to run the assistant

def quit():
    window.destroy()
  


canvas = Canvas(
    window,
    bg = "#FFFFFF",
    height = 1044,
    width = 1063,
    bd = 0,
    highlightthickness = 0,
    relief = "ridge"
)


canvas.place(x = 0, y = 0)
image_image_1 = PhotoImage(
    file=relative_to_assets("image_1.png"))
image_1 = canvas.create_image(
    531.0,
    67.0,
    image=image_image_1
)

canvas.create_rectangle(
    243.07237243652344,
    139.88125610351562,
    795.7180023193359,
    198.35620880126953,
    fill="#D9D9D9",
    outline="")

button_image_1 = PhotoImage(
    file=relative_to_assets("button_1.png"))
button_1 = Button(
    window,
    text='quit',
    image=button_image_1,
    borderwidth=0,
    highlightthickness=0,
    command=quit,
    relief="flat"
)
button_1.place(
    x=819.0,
    y=929.0,
    width=212.11502075195312,
    height=44.71614074707031
)



button_image_2 = PhotoImage(
    file=relative_to_assets("button_2.png"))
button_2 = Button(
    window,
    image=button_image_2,
    text='break',
    compound='center',
    borderwidth=0,
    highlightthickness=0,
    command=break_fun,
    relief="flat"
)
button_2.place(
    
    x=561.0,
    y=274.0,
    width=212.11502075195312,
    height=44.71614074707031
)



button_image_3 = PhotoImage(
    file=relative_to_assets("button_3.png"))
button_3 = Button(
    window,
     image=button_image_3,
    text='submit',
    compound='center',
    borderwidth=0,
     highlightthickness=0,
    command=fun,
    relief="flat"
    
)
button_3.place(
    x=227.0,
    y=274.0,
    width=212.11502075195312,
    height=44.71614074707031
)


canvas.create_text(
    261.4174499511719,
    155.93321228027344,
    anchor="nw",
   text="Enter your Query here",
    fill="#000000",
    font=("Inter", 22 * -1)
)

canvas.create_rectangle(
    227.0,
    341.0,
    773.0,
    1002.0,
    fill="#D9D9D9",
    outline="")

image_image_2 = PhotoImage(
    file=relative_to_assets("image_2.png"))
image_2 = canvas.create_image(
    114.0,
    500.0,
    image=image_image_2
)

canvas.create_text(
    56.0,
    232.0,
    anchor="nw",
    text="WIKIPEDIA\n\nCHATBOT",
    fill="#000000",
    font=("Inter", 22 * -1)
)

canvas.create_text(
    859.0,
    360.0,
    anchor="nw",
    text="ASK ANYTHING \nYOU WANT",
    fill="#000000",
    font=("Inter", 22 * -1)
)

image_image_3 = PhotoImage(
    file=relative_to_assets("image_3.png"))
image_3 = canvas.create_image(
    879.0,
    66.0,
    image=image_image_3
)

image_image_4 = PhotoImage(
    file=relative_to_assets("image_4.png"))
image_4 = canvas.create_image(
    184.0,
    66.0,
    image=image_image_4
)

image_image_5 = PhotoImage(
    file=relative_to_assets("image_5.png"))
image_5 = canvas.create_image(
    936.0,
    226.0,
    image=image_image_5
)

image_image_6 = PhotoImage(
    file=relative_to_assets("image_6.png"))
image_6 = canvas.create_image(
    504.0,
    295.0,
    image=image_image_6
)

image_image_7 = PhotoImage(
    file=relative_to_assets("image_7.png"))
image_7 = canvas.create_image(
    510.9999929208743,
    44.0,
    image=image_image_7
)

image_image_8 = PhotoImage(
    file=relative_to_assets("image_8.png"))
image_8 = canvas.create_image(
    927.0,
    717.0,
    image=image_image_8
)

image_image_9 = PhotoImage(
    file=relative_to_assets("image_9.png"))
image_9 = canvas.create_image(
    107.0,
    570.0,
    image=image_image_9
)

image_image_10 = PhotoImage(
    file=relative_to_assets("image_10.png"))
image_10 = canvas.create_image(
    115.0,
    392.0,
    image=image_image_10
)

image_image_11 = PhotoImage(
    file=relative_to_assets("image_11.png"))
image_11 = canvas.create_image(
    880.0,
    78.0,
    image=image_image_11
)

image_image_12 = PhotoImage(
    file=relative_to_assets("image_12.png"))
image_12 = canvas.create_image(
    915.0,
    215.0,
    image=image_image_12
)

image_image_13 = PhotoImage(
    file=relative_to_assets("image_13.png"))
image_13 = canvas.create_image(
    115.0,
    710.0,
    image=image_image_13
)

image_image_14 = PhotoImage(
    file=relative_to_assets("image_14.png"))
image_14 = canvas.create_image(
    919.0,
    536.0,
    image=image_image_14
)
window.resizable(False, False)

#function to get wikipedia summary
def get_wiki_summary(query, sentences=4):
    try:
        result = wikipedia.summary(query, sentences=sentences)
        return result
    except wikipedia.exceptions.PageError:
        return "Sorry, I couldn't find a Wikipedia page for that."
    except wikipedia.exceptions.DisambiguationError as e:
        return f"There are multiple pages for that query. Please be more specific. Options include: {e.options}"


def main():
    speak("Hello, I'm a Wikipedia chatbot. Ask me anything!")
   
entry=Entry(window,text='Enter your query here') 
entry.config(bg='white', fg='black')
entry.config(width=30)
   
entry.place(
x=243.07237243652344,
y=198.35620880126953,
width=552.6456298828125,
height=44.71614074707031)

if __name__ == "__main__":
    main()

window.mainloop()


