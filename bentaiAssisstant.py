import speech_recognition as sr
import pyttsx3 as pr
import webbrowser
import os 
import datetime

speaker = pr.init()
recongnizer = sr.Recognizer()
mic = sr.Microphone()

def talk(text):
    print(f"Assistant: {text}")
    speaker.say(text)
    speaker.runAndWait()

def take_command():
    try:
        with mic as source:
            print("listening ....")
            
            recongnizer.adjust_for_ambient_noise(source)
            voice = recongnizer.listen(source)
            command = recongnizer.recognize_google(voice, language='en-in')

            return command.lower()
    except Exception as e:
        return "none"
if __name__ == "__main__":
    talk("hello souvik, how can i help you")
    while True:
        text = take_command()
        if text == "none":
            talk("say that again please")
        print(f"you said: {text}")
        if "youtube" in text:
            talk("opening youtube")
            webbrowser.open("www.youtube.com")
        
        elif "vs code" in text: 
            talk("opening vs code")
            os.startfile(r"C:\Users\souvi\AppData\Local\Programs\Microsoft VS Code\Code.exe")

            
        elif "google" in text:
            talk("opening google")
            webbrowser.open("www.google.com")
        elif "gemini" in text:
            talk("opening gemini")
            webbrowser.open("gemini.google.com")
        elif "date" in text:
            date = datetime.datetime.now().strftime("%d/%m/%Y")
            talk(f"souvik today's date is {date}")
        elif "who are you" in text or "define yourself" in text:
            talk("I am your personal assistant created by souvik. I am here to make your life easier. You can command me to open applications, search the web, and tell you the date and time.")
        elif "who made you" in text or "who created you" in text:
            talk("I was created by souvik.")
        elif "your name" in text:
            talk("My name is bentai assistant.")
        elif "keep quiet" in text or "be quiet" in text:
            talk("ok souvik, i will be quiet for 5 seconds")
            recongnizer.pause_threshold = 5
        elif "joke" in text:
            talk("Why did the scarecrow win an award? Because he was outstanding in his field!")
        elif " temperature" in text:
            talk("The current temperature is 25 degrees Celsius.")
        elif "weather" in text:
            talk("The weather today is sunny with a high of 30 degrees Celsius.")
            webbrowser.open("https://www.google.com/search?q=weather+today&sca_esv=aef7960d6ac611d8&rlz=1C1CHBF_enIN1142IN1142&sxsrf=AE3TifPSxsFK49eOtiwHKPBb2FG3BftN2Q%3A1763920485461&udm=50&fbs=AIIjpHxU7SXXniUZfeShr2fp4giZrjP_Cx0LI1Ytb_FGcOviEiTm5uW1q0uNfK7KsnoL8hWZUZ3ZEPhe0cPqXxrOlmBaXNrzSbxDmRd08BPr8JCE3j7NO2M8wRUiHVCUTUzWwSrMdy8mMBaY0wUWGE3eGAC9NQp65Cm5gVSZNebtSuhmGhl1q0GJwZxYY7ZaqJSBd5buhuV7yddXrkE709VeUwSDpH1AiA&aep=1&ntc=1&sa=X&ved=2ahUKEwjpvsrv64iRAxWlaPUHHfsEHiwQ2J8OegQIChAE&biw=1536&bih=730&dpr=1.25&mstk=AUtExfDRiutMR-KgOvKocMjXSXUK3BfM-FOB0qQ-gubZsYutppuyzRyMjpT85e_-Vg5uJ0Zi8GK4DoaPhelJcS8bcPMy1yBLL-FhgdRCOQirPnN9fm_QYd9Iat1YjP2J-gCAjlJa_lTVYY5mOaUidM66vp4hIOVK1pFV50bpbvayEuVt9_P6MlXrsb9I1y74rNXXkCnrYpE-DwmdU_lpktlv9sI5Sc19uH3xgeoSyisNI0DZXee8vZzpVSgeLmlgM_OJhFJo8WZIvn2ePdZThFH_Z1WkBu1mzYKqTd1poPVkxsH738aQeUS9JpiNf6URRuwVfivFCrYTvwnTYQ&csuir=1&mtid=d0ojaYSHIYyaseMPo8vfsQ0")
        elif "news" in text:
            talk("Here are the latest news headlines.")
            webbrowser.open("https://news.google.news.com")
        elif "name" in text:
            talk("My name is bentai assistant.")
        elif "time" in text:
            time = datetime.datetime.now().strftime("%H:%M:%S")
            talk(f"souvik the time is {time}")
       
        elif "quit" in text or "stop" in text or "exit" in text:

            talk("ok souvik, bye bye")
            break