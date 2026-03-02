# Jarvis - Virtual Voice Assistant

Jarvis is a Python-based virtual voice assistant integrated with a graphical user interface (GUI) built using PyQt5. Designed to automate basic computer tasks and fetch information on the web, Jarvis uses speech recognition to listen to your commands and text-to-speech to respond interactively. 

## Features

- **Voice Interaction:** Built-in Speech Recognition and Text-To-Speech (pyttsx3).
- **GUI Interface:** Modern interface using PyQt5 with active visual feedback (GIFs).
- **System Automation:** Can perform OS-level tasks like shutdown, restart, sleep, opening command prompt, opening the camera, and taking screenshots.
- **System Specifications:** Reports on battery percentage, RAM usage, and total/available storage (psutil).
- **Web Browsing & Search:** Opens Google, Youtube, Wikipedia, StackOverflow, and Facebook. Can fetch Wikipedia definitions over voice.
- **Information Fetching:** Tells time, daily news, IP Address, current location, temperature, and weather tracking using OpenWeatherMap API.
- **Messaging:** Sends WhatsApp messages via pywhatkit and handles Emails via smtplib.
- **Entertainment:** Plays local music, tells programming jokes (pyjokes), and more.
- **Calculations:** Capable of voice-based binary mathematical calculations (addition, subtraction, multiplication, division).
- **Security/Privacy:** Can hide or unhide all files within a specific folder through voice commands.

## Prerequisites

Python 3.x is required. Install the necessary packages via pip:

```bash
pip install pyttsx3 SpeechRecognition opencv-python requests wikipedia pywhatkit pyjokes pyautogui psutil pywikihow beautifulsoup4 speedtest-cli PyQt5
```

## How to Run

1. Clone or download the repository to your local system.
2. In the `final.py` and `jarvisfinal.py` scripts, ensure that the path variables (for GUI gifs, music folder, presentation, etc.) match your local directory structure. Update the paths originally set to `C:/MP/...`
3. Run the main assistant file:
   ```bash
   python jarvisfinal.py
   ```
4. Click on the "Run" button in the GUI to start the assistant's listening thread. The assistant will wake up on hearing keywords like "wake up" or "good".

## Credits

Developed by Vertika Sood and team to implement a functional rational agent as a helpful virtual assistant on Windows.
