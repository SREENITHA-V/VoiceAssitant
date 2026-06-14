import speech_recognition as sr # pyright: ignore[reportMissingImports]
from processing import process_query

#create recognize


#access the microphone
r = sr.Recognizer()
r.energy_threshold = 300
r.dynamic_energy_threshold = True

with sr.Microphone() as source:
    #print("Listening...")

    #reduce backgroundnoise 
    r.adjust_for_ambient_noise(source, duration=1)
    audio = r.listen(source, timeout=5, phrase_time_limit=5)
    print("Recognising...")

    #listen for the audio
    #audio = r.listen(source)
    

#conversion of speech to text 
try:
    text=r.recognize_google(audio)
    print("You said: {}".format(text))

    #process_query(text)                          processing the query and generating answer
    answer = process_query(text)
    print("Answer:", answer)
except sr.UnknownValueError:
    print("Could not understand audio")
except sr.RequestError as e:
    print("Error occurred; {0}".format(e))
except Exception as e:
        print("Error:", e)
