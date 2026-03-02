from datetime import datetime
from email.mime import audio
import importlib
from importlib import import_module
from importlib.metadata import version
import operator
#from lib2to3.pytree import _Results
from socket import timeout
from unittest import result
from cv2 import VideoCapture
from django.template import Engine
import datetime
import pyttsx3
import speech_recognition as sr
import os
import numpy
import cv2
import random
from requests import get
import webbrowser
import wikipedia
import pywhatkit as kit
import socket
import smtplib
import sys
import pyjokes
import pyautogui
import time
import requests
import shutil
import psutil
import operator
import os
from pywikihow import search_wikihow
from bs4 import BeautifulSoup
import speedtest
from PyQt5 import QtWidgets, QtCore, QtGui
from PyQt5.QtCore import QTimer, QTime, QDate, Qt
from PyQt5.QtGui import QMovie
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from PyQt5.uic import loadUiType
from final import Ui_MainWindow
from dotenv import load_dotenv

load_dotenv()


os.environ["QT_AUTO_SCREEN_SCALE_FACTOR"] = "1"
os.environ["QT_SCREEN_SCALE_FACTORS"] = "1"
os.environ["QT_SCALE_FACTOR"] = "1"

engine = pyttsx3.init('sapi5')
voices = engine.getProperty ('voices')
#print (voices[0].id)
engine.setProperty ('voice',voices[0 ].id)
engine.setProperty('rate',175)

# text to speech 

def speak(audio):
    engine.say(audio)
    print(audio)
    engine.runAndWait()

# it takes input from user in voice 

def takeCommand(self):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            r.pause_threshold = 1
            audio = r.listen(source)

        try:
            print("Recognizing...")    
            query = r.recognize_google(audio, language='en-in')
            print(f"User said: {query}\n")

        except Exception as e:
            # print(e)    
            print("Say that again please...")  
            return "None"
        query = query.lower()
        return query

    # To wish 

def wishMe():
        hour = int(datetime.datetime.now().hour)
        tt = time.strftime("%I:%M %p")
        if hour>= 0 and hour<12:
            speak(f"Good Morning mam ! its {tt}")

        elif hour>= 12 and hour<18:
            speak(f"Good Afternoon mam ! its {tt}")

        else:
            speak(f"Good Evening mam ! its {tt}")

        speak("System is fully online for your commands")
        speak("I am your Assistant Jarvis 1 point O, How can I help you")


    # to send email

def sendEmail(to,content):
        server = smtplib.SMTP('smtp.gmail.com',587)
        server.ehlo()
        server.starttls()
        # Ensure your EMAIL and APP_PASSWORD are set correctly in your .env file
        server.login(os.environ.get('GMAIL_USER'), os.environ.get('GMAIL_APP_PASSWORD')) 
        server.sendmail(os.environ.get('GMAIL_USER'), to, content)
        server.close()

    # for news updates

def news():
        news_api_key = os.environ.get('NEWS_API_KEY')
        main_url = f'http://newsapi.org/v2/top-headlines?sources=techcrunch&apiKey={news_api_key}' 

        main_page = requests.get(main_url).json()
        #print main_page
        articles = main_page["articles"]
        #print articles
        head = []
        day = ["first","second","third","fourth","fifth","sixth","seventh","eighth","ninth","tenth"]
        for ar in articles:
            head.append(ar["title"])
        for i in range (len(day)):
            speak(f"today's {day[i]} news is {head[i]}")

def WhatsappMsg(self):
    speak('Tell me the name of the person')
    name = self.takeCommand()

    if 'suyash' in name:
        speak('tell me the message')
        msg = self.takeCommand()
        speak('tell me the time when you want to send the message, at what hour you want to send it')
        hour = int(self.takeCommand())
        speak('And at what minute')
        min = int(self.takeCommand())
        speak('Okay mam, Message will be sent')
        kit.sendwhatmsg('+919152315804',msg,hour,min,20)

    else:
        speak('tell me the phone number')
        phone = int(self.takeCommand)
        ph = '+91' + phone
        speak('tell me the message')
        msg = self.takeCommand()
        speak('tell me the time when you want to send the message, at what hour you want to send it')
        hour = int(self.takeCommand())
        speak('And at what minute')
        min = int(self.takeCommand())
        speak('Okay mam, Message will be sent')
        kit.sendwhatmsg(ph,msg,hour,min,20)


#to call gui thread

class MainThread(QThread):
    def __init__(self):
        super(MainThread,self).__init__()

    # it takes input from user in voice 

    def takeCommand(self):
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            r.pause_threshold = 1
            audio = r.listen(source)

        try:
            print("Recognizing...")    
            query = r.recognize_google(audio, language='en-in')
            print(f"User said: {query}\n")

        except Exception as e:
            # print(e)    
            print("Say that again please...")  
            return "None"
        query = query.lower()
        return query
    
    #hot word wakeup and quit function loop to keep assistant active on background

    def run(self):
        while True:
            self.query = self.takeCommand()
            if "wake up" in self.query or "are you there" in self.query or "good" in self.query:
                self.TaskExecution()
            elif "goodbye" in self.query or "quit" in self.query:
                speak("I am shutting down my operations, have a great day mam")
                sys.exit()

    # WakeUp Loop

    def TaskExecution(self):

        #to call wichMe function

        wishMe()

        while True:

            self.query = self.takeCommand().lower()

            if 'how are you' in self.query:
                speak("I am fine, Thank you")
                speak("How are you, mam")
                
            elif 'fine' in self.query: #"good" in query:
                speak("It's good to know that your fine")

            elif 'say' in self.query or 'hi' in self.query or 'hii' in self.query:
                speak("hello mam, how are you, I hope you will be fine, I will not disturb you both more, you guys can talk, I have some task to doo, bye bye")
            
            elif "who made you" in self.query or "who created you" in self.query:
                speak("I have been created by Astha Mishra.")

            elif "thank" in self.query:
                speak("Its my pleasure mam, I am always there for your help")

            elif "Hello" in self.query:
                speak("Hello mam, is there any thing that I can do")

            elif"who are you" in self.query or "what are you" in self.query:
                speak("I am Jarvis 1 point o, I am virtual voice assistant for windows, I have beed developed by Astha Mishra to automate some basic task in pc")

            elif"I love you" in self.query:
                speak("Sorry I am not a human, But I am taken by Veronica")

            #logic building for task

            elif"What can you do" in self.query or "function" in self.query or "functions" in self.query:
                speak("I can perform many task, like, I can perform search on google, I can play any video on youtube, I can tell you daily news, I can even do some fuctions on your system, I can be your friend too")

            elif "open notepad" in self.query:
                npath = "C:\MP\Final Jarvis\\notepad.txt"
                speak('Opening Notepad')
                os.startfile(npath)

            elif "introduce" in self.query:
                ppt = "C:\MP\Final Jarvis\intro.pptx"
                speak ('Please wait for a second, let me find my presentation that I have prepared for the day')
                os.startfile(ppt)
                time.sleep(3)
                pyautogui.keyDown("shift")
                pyautogui.keyDown("f5")
                time.sleep(1)
                pyautogui.keyUp("shift")
                speak("Hello, welcome to my presentation, I am glad that i got the opportunity to introduce my self by my own ")
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                speak("So, before moving forward there is an question")
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                speak("That, Who am I ? So My good name is Jarvis and I have been developed by Astha Mishra")
                speak("By the name of Jarvis, I know you might have got the idea")
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                speak("that i am being inspired by jarvis from iron man movie, but that is bit hypothetical, and yes I can't bring you any iron man suit for you so don't expect that, still I can do many other things to make your life easy, So, again you might have a quiston")
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                speak("that what can I do ? so there are two types of task that I can perform in your system, first is")
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                speak("Web based Task, as web came into picture, yes I am connected to internet, I can give you any information from internet as well as I can do some basic task, so you dont need to be distracted from your work, like I can play any video for you on youtube, I can send message on whatsapp, I can tell you any recipe, and many more, and the second one is")
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                speak("Os based task, I can help you to do many task in your system that is based on your os, like I can access your repository for you, I can give you summary of your system status, I can launch any application from your system, and many more, So what am I ?")
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                speak("Am I an Artifical Intelligence ? answer for this question can be yes, and also can be no, because")
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                speak("Artifical intelligence is very much advance thing, and if you compare it with me, then I am just at level 1, or in technical term, I am an rational agent, I can only do what is been programed, and I dont have my own Natural Language Processing brain, Due to that we are working on my self, so in future I can be an full and functional artifical intelligence, that can also react, reply or talk by its own, As furture enhancement came into picture lets talk about what are our future goals")
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                speak("Our main goal is to make me more interactive, so I should have always something to speak and peform")
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                speak("and we are planning to make web version of my self, so that i can be assess from the web too, or you can get my exe file to install in your system")
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                speak("plus we are also tying to put a brain into me, by which I can interact with you more humanly and after all of this, we will try to get into andriod too, I think these were too much information for you")
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                speak("I hope I did not bored you, so this was my introduction, thank you so much for paying attension")
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                pyautogui.keyDown('enter')
                pyautogui.keyUp('enter')
                pyautogui.keyDown('alt')
                pyautogui.keyDown('f4')
                time.sleep(1)
                pyautogui.keyUp('alt')


            elif "close notepad" in self.query:
                speak("okay mam, Closing notepad")
                os.system("taskkill /f /im notepad.exe")

            elif "open command prompt" in self.query:
                speak('Opening Command Prompt')
                os.system("start cmd")

            elif "open camera" in self.query:
                speak('Opening Camera')
                cap = cv2.VideoCapture(0)
                while True:
                    ret, img = cap.read()
                    cv2.imshow('webcam', img)
                    k = cv2.waitKey(50)
                    if k==27:
                        break;
                cap.release()
                cv2.destroyAllWindows()

            elif "play song" in self.query:
                speak('Okay playing song')
                music_dir = 'C:\MP\Final Jarvis\song'
                songs = os.listdir(music_dir)
                print(songs) 
                #rd = random.choice(songs)
                for song in songs:
                    if song.endswith('.mp3'):
                        os.startfile(os.path.join(music_dir, song))

            elif "ip address" in self.query:
                    ip = requests.get('https://api.ipify.org').text
                    print(ip)
                    speak(f"Your ip address is {ip}")

            elif 'the time' in self.query:
                strTime = datetime.datetime.now().strftime("%H:%M:%S")    
                speak(f"mam, the time is {strTime}")

            #to get info from wikipedia

            elif "wikipedia" in self.query:
                speak("searching wikipedia....")
                self.query = self.query.replace("wikipedia","")
                results = wikipedia.summary(self.query, sentences=4)
                speak("accoring to wikipedia")
                speak(results)
                print(results)

            elif "what is" in self.query or "who is" in self.query or "who was" in self.query:
                self.query = self.query.replace("wikipedia","")
                results = wikipedia.summary(self.query, sentences=2)
                speak(results)
                print(results)

            #to perform Google Search

            elif 'open google' in self.query:
                speak("mam what should I search on google")
                cm = self.takeCommand().lower()
                speak('This is what I found on google')
                webbrowser.open(f"{cm}")

            elif 'google search' in self.query:
                speak('This is what I found on google')
                self.query = self.query.replace("Sara","")
                self.query = self.query.replace("google search","")
                kit.search(self.query)

            elif 'open stackoverflow' in self.query:
                webbrowser.open("stackoverflow.com")   

            elif 'open facebook' in self.query:
                webbrowser.open("https://www.facebook.com/")

            elif 'close' in self.query:
                pyautogui.keyDown('alt')
                pyautogui.keyDown('f4')
                time.sleep(1)
                pyautogui.keyUp('alt')

            elif 'keyboard' in self.query:
                pyautogui.keyDown('f5')

            elif 'send message on whatsapp' in self.query:
               WhatsappMsg(self)

            #to play youtube videos

            elif 'youtube' in self.query:
                speak("mam What should I play on youtube")
                vid = self.takeCommand().lower()
                speak('Opening Youtube')
                kit.playonyt({vid})

            elif 'Full screen' in self.query or 'full screen' in self.query or 'fullscreen' in self.query:
                pyautogui.keyDown('F')

            elif 'play' in self.query or 'pause' in self.query:
                pyautogui.keyDown('K')

            elif 'mute' in self.query or 'unmute' in self.query:
                pyautogui.keyDown('M')

            #Calling sendEmail Function

            elif 'email to suyash' in self.query:
                try:
                    speak("What should I say?")
                    content = self.takeCommand().lower()
                    to = os.environ.get('GMAIL_USER') # Sending email to yourself as per original logic
                    sendEmail(to,content)
                    speak("Email has been sent to suyash")
                
                except Exception as e:
                    print(e)
                    speak("Sorry mam I am not able to send email to suyash")

            #to set alarm

            elif "set alarm" in self.query:
                nn = int(datetime.datetime.now().hour)
                if nn==22:
                    music_dir = 'C:\MP\Final Jarvis\song'
                    songs = os.listdir(music_dir)
                    os.startfile(os.path.join(music_dir, songs[0]))

            #for jokes

            elif "tell me a joke" in self.query:
                joke = pyjokes.get_joke()
                speak(joke)

            #for system power off, Restart or Sleep

            elif "shutdown" in self.query:
                speak("Okay mam, shutting down")
                os.system("shutdown /s /t 5")

            elif "restart" in self.query:
                speak ("okay mam, restarting the system")
                os.system("shutdown /r /t 5")

            elif "sleep" in self.query:
                speak("Okay mam, Putting system on sleep")
                os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

            #switching between the windows

            elif "switch the window"in self.query:
                pyautogui.keyDown("alt")
                pyautogui.keyDown("tab")
                time.sleep(1)
                pyautogui.keyUp("alt")
            
            #Calling news Function for news update

            elif "tell me news" in self.query:
                speak("please wait for a moment mam while I am fetching the news")
                news()
                
            #to find location 

            elif "where am i" in self.query or "where are we" in self.query:
                speak("wait mam, let me check")     
                try:
                    ipAdd = requests.get('https://api.ipify.org').text
                    print(ipAdd)
                    url = 'https://get.geojs.io/v1/ip/geo/'+ipAdd+'.json'
                    geo_requests = requests.get(url)
                    geo_data = geo_requests.json()
                    #print(geo_data)
                    city = geo_data['city']
                    country =  geo_data['country']
                    speak(f"mam I am not sure but I think that we are in {city} city of country {country}")
                except Exception as e:
                    speak('I am really sorry mam due to some kind of network issue i am not able to find where we are')
                pass

            elif 'location' in self.query:
                speak('Okay mam please wait for a sec')
                webbrowser.open('https://www.google.com/maps/@19.1198275,72.8931885,16z')

            elif "temperature" in self.query:
                search = "temperature in mumbai"
                url = f"https://www.google.com/search?q={search}"
                r = requests.get(url)
                data = BeautifulSoup(r.text,"html.parser")
                temp = data.find("div",class_="BNeawe").text
                speak(f"current{search} is {temp}")

            #to check weather

            elif "weather" in self.query:
                speak("Please wait for a moment, I am checking the data ")
                ipAdd = requests.get('https://api.ipify.org').text
                print(ipAdd)
                url = 'https://get.geojs.io/v1/ip/geo/'+ipAdd+'.json'
                geo_requests = requests.get(url)
                geo_data = geo_requests.json()
                print(geo_data)
                city = geo_data['city']
                api_key = os.environ.get('OPENWEATHERMAP_API_KEY')
                city_name = city
                url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}"
                response = requests.get(url)
                data = response.json()
                weather = data["weather"][0]["main"]
                temperature = data["main"]["temp"]
                humidity = data["main"]["humidity"]
                pressure = data["main"]["pressure"]
                speak(f"As per the collected data, Todays Weather in {city_name} is: {weather}")
                speak(f"and Temperature is: {temperature - 273.15} Degree celsius")
                speak(f"Humidity is approx: {humidity}%")
                speak(f"and air Pressure is around: {pressure} hPa")

            #System status

            elif "system" in self.query:
                battery = psutil.sensors_battery()
                plugged = battery.power_plugged
                percent = battery.percent
                if plugged:
                    status = "plugged in"
                    speak(f"Your System battery is: {percent}% and it is ({status}) with a charger")
                    ram = psutil.virtual_memory()
                    total_ram = ram.total
                    available_ram = ram.available
                    used_ram = ram.used
                    speak(f"Your system is using {used_ram / 1024 / 1024:.2f} MB of ram out of  {total_ram / 1024 / 1024:.2f} MB")
                    storage = psutil.disk_usage('/')
                    total_storage = storage.total
                    used_storage = storage.used
                    free_storage = storage.free
                    speak(f"Your System has used over {used_storage / 1024 / 1024:.2f} MB of the storage out of  {total_storage / 1024 / 1024:.2f} MB ")
                else:
                    status = "not plugged in"
                    speak(f"Your System battery is: {percent}% and it is ({status}) with a charger")
                    ram = psutil.virtual_memory()
                    total_ram = ram.total
                    available_ram = ram.available
                    used_ram = ram.used
                    speak(f"Your system is using {used_ram / 1024 / 1024:.2f} MB of ram out of  {total_ram / 1024 / 1024:.2f} MB")
                    storage = psutil.disk_usage('/')
                    total_storage = storage.total
                    used_storage = storage.used
                    free_storage = storage.free
                    speak(f"Your System has used over {used_storage / 1024 / 1024:.2f} MB of the storage out of  {total_storage / 1024 / 1024:.2f} MB ")


            #to take screen shot

            elif "take a screenshot" in self.query or"take screen shot" in self.query:
                speak("please tell the name of the img file of this screenshot")
                filename = self.takeCommand().lower()
                speak("mam, please hold the screen for few second I am taking the screen shot")
                img = pyautogui.screenshot()
                img.save(f"{filename}.png")
                time.sleep(3)
                speak("I am done mam, the screen shot is saved in our main folder")

            #to hide files and folder

            elif "hide all the files of this folder" in self.query or "make this folder visible to everyone" in self.query:
                speak("mam can you please tell me once again should I hide this folder or make it visible to everyone")
                condition = self.takeCommand().lower()
                if "hide" in condition:
                    os.system("attrib +h /s /d")
                    speak ("mam, as you said all files in the folder is hidden for everyone now")

                elif "visible" in condition:
                    os.system("attrib -h /s /d")
                    speak("mam,as you said all files in the folder is visible to everyone now")

                elif "leave it" in condition or "leave it for now" in condition:
                    speak("okay mam files are untouched")

            #mathematical calulations

            elif "do some calculations" in self.query or "do some calculation" in self.query:
                r = sr.Recognizer()
                with sr.Microphone() as source:
                    speak("Say what you want to calulate")
                    print("listening.....")
                    r.adjust_for_ambient_noise(source)
                    audio = r.listen(source)
                my_string=r.recognize_google(audio)
                print(my_string)
                def get_operator_fn(op):
                    return{
                        '+' : operator.add,
                        '-' : operator.sub,
                        'x' : operator.mul,
                        'divided' : operator.__truediv__,
                        }[op]
                def eval_binary_expr(op1,oper,op2):
                    op1,op2 =int(op1), int(op2)
                    return get_operator_fn(oper)(op1, op2)
                speak("your result is")
                speak(eval_binary_expr(*(my_string.split())))

            #to scrape data from wikki to how to do something

            elif "activate how to do mode" in self.query:
                speak("How to do mode is activated plese tell me what you want to know")
                how = self.takeCommand()
                max_results =1
                how_to = search_wikihow(how,max_results)
                assert len(how_to) == 1
                how_to[0].print()
                speak(how_to[0].summary)

            #to check our desktop battery

            elif "how much power left" in self.query or "how much power we have" in self.query or "battery" in self.query:
                battery = psutil.sensors_battery()
                percentage = battery.percent
                speak(f"mam our system have {percentage} percent battery left")

            elif "internet speed" in self.query:
                speak("please wait for ten seconds, I will just check and get back to you")
                st = speedtest.Speedtest()
                dl = st.download()
                up = st.upload()
                speak(f"mam we have {dl} bit per seconds of downloading speed and {up} bit per seconds of uploading speed")

            #to break the loop and return to no execution mode
            
            elif 'you can rest now' in self.query:
                speak("Thank you so much for using me, you can wake me up in case of any help")
                break

            #to exit the program 

            elif 'goodbye' in self.query or "quit" in self.query:
                speak("I am shutting down my operations, have a great day mam")
                sys.exit()

#defining buttons of gui with hot word

startExecution = MainThread()

class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.startTask)
        self.ui.pushButton_2.clicked.connect(self.close)

    def startTask(self):
        self.ui.movie = QtGui.QMovie("C:/MP/Backup Jarvis/7VTh.gif")
        self.ui.label.setMovie(self.ui.movie)
        self.ui.movie.start()
        self.ui.movie = QtGui.QMovie("C:/MP/Backup Jarvis/T8bahf.gif")
        self.ui.label_2.setMovie(self.ui.movie)
        self.ui.movie.start()
        self.ui.movie = QtGui.QMovie("C:/MP/Backup Jarvis/ezgif.com-crop.gif")
        self.ui.label_3.setMovie(self.ui.movie)
        self.ui.movie.start()
        self.ui.movie = QtGui.QMovie("C:/MP/Backup Jarvis/ezgif.com-crop (1).gif")
        self.ui.label_4.setMovie(self.ui.movie)
        self.ui.movie.start()
        timer = QTimer(self)
        timer.timeout.connect(self.showTime)
        timer.start(1000)
        startExecution.start()

    def showTime(self):
        current_time = QTime.currentTime()
        current_date = QDate.currentDate()
        lable_time = current_time.toString('hh:mm:ss')
        lable_date = current_date.toString(Qt.ISODate)
        self.ui.textBrowser.setText(lable_date)
        self.ui.textBrowser_2.setText(lable_time)


app = QApplication(sys.argv)
final = Main()
final.show()
exit(app.exec_())
