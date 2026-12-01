import speech_recognition as sr
import socketio

recognizer = sr.Recognizer()
sio = socketio.Client()
todoList = []

def addToDo(text: str):
    if text in todoList:
        return
    sio.emit('add_todo', {'text': text})

def getList():
    todoList = sio.emit('getCurrentList')

def removeTodo(text: str):
    sio.emit('remove_todo',{'text':text})
def findAndRemoveToDO(text: str):
    sio.emit('findAndRemove_todo',{'text': text})
def runProgram():
    sio.connect('http://localhost:5000')
    with sr.Microphone() as source:
        print("Adjusting for noise...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
    text = ""
    while "stop" not in text.lower():
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio)
            print("Stated: " + text)
            if "add to do" in text.lower():
                task = text.lower().split("add to do", 1)[1].strip()
                if task:
                    addToDo(task)
            elif "remove to do" in text.lower():
                task = text.lower().split("remove to do", 1)[1].strip()
                if task:
                    findAndRemoveToDO(task)
        except sr.UnknownValueError:
            print("Audio not understood")
        except sr.RequestError as e:
            print(f"Could not request results; {e}")

    sio.disconnect()


if __name__ == '__main__':
    runProgram()
