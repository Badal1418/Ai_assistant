import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
import google.generativeai as genai
import re

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi ="034d52ecfffe4da282f3703c3298f2c6" 

def speak(text):
    engine = pyttsx3.init()
    engine.setProperty("rare", 150)

    voices = engine.getProperty("voices")
    engine.setProperty("voices", voices[1].id)

    engine.say(text)
    engine.runAndWait()

def clean_text_for_speech(text):
    # Remove all markdown symbols: *, _, `, -, etc.
    text = re.sub(r"[*_`•]", "", text)             # Remove bullets and markdown
    text = re.sub(r"\s*:\s*", ": ", text)          # Fix spacing around colons
    text = re.sub(r"\n+", ". ", text)              # Convert newlines to sentences
    text = re.sub(r"\s{2,}", " ", text)            # Remove extra spaces
    text = text.strip()                            # Trim whitespace
    return text

def aiProcess(command):
          genai.configure(api_key="AIzaSyDkx1eDU5ffgMnqKZfbOY9Nbxt7QXQs9rk")

          model = genai.GenerativeModel(model_name="gemini-2.0-flash")
          response = model.generate_content(command)
          raw_text = response.text

          clean_output = clean_text_for_speech(raw_text)
          print(clean_output)
          speak(clean_output)
          return(clean_output)
          
          #print(response.text)
          #speak(response.text)
          #return(response.text)

def processCommand(c):
     if "open google" in c.lower():
          webbrowser.open("https://google.com")
     elif "open instagram" in c.lower():
          webbrowser.open("https://instagram.com")
     elif "open youtube" in c.lower():
          webbrowser.open("https://youtube.com")
     elif "open facebook" in c.lower():
          webbrowser.open("https://facebook.com")
     elif "open linkedin" in c.lower():
          webbrowser.open("https://linkedin.com")
     elif c.lower().startswith("play"):
          song = c.lower().split(" ")[1]
          link = musicLibrary.music[song]
          webbrowser.open(link)

     elif "news" in c.lower():
          
               r = requests.get(f"https://newsapi.org/v2/top-headlines?sources=bbc-news&apiKey={newsapi}")
               if r.status_code == 200:
                    # Parse the JSON responce
                    data = r.json()
                    # Extract the articles
                    articles = data.get("articles", [])
                    #  the headlines
                    for article in articles:
                         print(article["title"])
                         speak(article["title"])
                    else:
                          print("Sorry I couldn't fetch the news")

     else:
          # Let genAI handle the request
          output = aiProcess(c)
          
         
          
          

if __name__ == "__main__":
    speak("Hello sir, Jarvis is here........")
    while True:
        #Listen for wake word "Jarvis"
        #obtain audio from the microphone
        r = sr.Recognizer()
         
        print("recognizing.........")
        try:
                with sr.Microphone() as source:
                    print("Listening......")
                    audio = r.listen(source, timeout=2, phrase_time_limit=2)
           
                word = r.recognize_google(audio)
                if(word.lower() == "jarvis"):
                     speak("Yes sir")
                     #Listen for command
                     with sr.Microphone() as source:
                        print("Jarvis Active......")
                        audio = r.listen(source)
                        command = r.recognize_google(audio)

                        processCommand(command)
        except Exception as e:
                print("Can't here; {0}".format(e))