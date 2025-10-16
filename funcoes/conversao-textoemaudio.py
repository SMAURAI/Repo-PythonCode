import pyttsx3

def falar(texto):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  # velocidade da fala
    engine.setProperty('voice', 'brazil')  # escolha de voz (ajustável)
    engine.say(texto)
    engine.runAndWait()

def main():
    texto = input("Diga o que devo falar: ")
    falar(texto)

if __name__ == "__main__":
    main()