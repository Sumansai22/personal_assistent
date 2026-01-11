from math import remainder
import speech_recognition as sr
import pyttsx3
import datetime as dt
import pywhatkit as pk
import wikipedia as wiki
import webbrowser as wb



listener = sr.Recognizer()

speaker = pyttsx3.init()

# RATE
rate = speaker.getProperty('rate')   # getting details of current speaking rate
print (rate)                        # printing current voice rate
speaker.setProperty('rate', 180)


voices = speaker.getProperty('voices')       # getting details of current voice
#speaker.setProperty('voice', voices[0].id)  # changing index, changes voices. o for male
speaker.setProperty('voice', voices[1].id)   # changing index, changes voices. 1 for female


def speak(text):
    speaker.say(text)
    speaker.runAndWait()

va_name = 'soni'

speak('HELLO IAM SONI,YOUR VIRTUAL ASSISTANT,HOW CAN I HELP YOU')

def speak(text):
    speaker.say('yes sir,' + text)
    speaker.runAndWait()

def take_command():
    command = ''
    try:
        with sr.Microphone() as source:
             listener.speaker_threshold =10000
             listener.adjust_for_ambient_noise(source, duration=1.2)
             print('listening...')
             voice = listener.listen(source)
             command = listener.recognize_google(voice)
             command = command.lower()
             if va_name in command:
                command = command.replace(va_name + ' ', '')
                # print(command)
                # speak(command)
                

            
    except:
        print("could not recognize your voice") 
    return command  
while True:
   user_command = take_command()
   if 'close' in user_command:
       print('see you sir,have a nice day')
       speak('see you sir,have a nice day')
       break
   elif 'time' in user_command:
         current_time = dt.datetime.now().strftime("%I:%M %p")
         print(current_time)
         speak('current time is ' + current_time)
   elif 'date' in user_command:
          current_date = dt.date.today()
          print(current_date)
          speak('current date is ' + str(current_date))
   elif 'play' in user_command:
       user_command = user_command.replace('play', '')
       print('playing' + user_command)
       speak('playing' + user_command + 'ok sir')
       pk.playonyt(user_command)
       break
   elif 'search for' in user_command:
        user_command = user_command.replace('search for', '')
        print('searching for' + user_command)
        speak('searching for' + user_command)
        pk.search(user_command)
        break
   elif 'what or tell me about' in user_command:
        user_command = user_command.replace('what or tell me about', '')
        print('searching for' + user_command)
        speak('searching for' + user_command)
        wiki.summary(user_command)
        break
   elif 'set a reminder' in user_command:
       print('what should i remaind you about sir')
       speak('what should i remaind you about sir')
       reminder = take_command()
       print('remaindering you to' + reminder + 'yes sir')
       speak('remaindering you to' + reminder + 'yes sir')
       break
   elif 'climate' in user_command:
       print('opening climate information')
       speak('opening climate information')
       wb.open('https://www.google.com/search?q=weather&rlz=1C1GCEA_enIN1184IN1184&oq=weather&gs_lcrp=EgZjaHJvbWUyEwgAEEUYJxg5GEYYgAIYgAQYigUyDQgBEAAYkgMYgAQYigUyDQgCEAAYkgMYgAQYigUyCggDEAAYsQMYgAQyCggEEAAYsQMYgAQyCggFEAAYsQMYgAQyCggGEAAYsQMYgAQyBggHEEUYPNIBCDQwMzFqMGo3qAIAsAIA&sourceid=chrome&ie=UTF-8&zx=1768146078899&no_sw_cr=1')
   else:
       speak('I can\'t understand please say again sir')