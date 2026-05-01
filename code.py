import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr

translations = {
    "кот": "cat", "собака": "dog", "яблоко": "apple", "молоко": "milk", "солнце": "sun",
    "банан": "banana", "школа": "school", "друг": "friend", "окно": "window", "жёлтый": "yellow",
    "технология": "technology", "университет": "university", "информация": "information", 
    "произношение": "pronunciation", "воображение": "imagination"
}

words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}

def record_and_recognize():
    duration = 5 
    fs = 44100
    print("🎤 Говори перевод...")
    
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype="int16")
    sd.wait()
    wav.write("temp.wav", fs, recording)

    recognizer = sr.Recognizer()
    with sr.AudioFile("temp.wav") as source:
        audio = recognizer.record(source)
    
    try:
        return recognizer.recognize_google(audio, language="en-US").lower()
    except:
        return None

def start_game():
    print("🎮 Добро пожаловать в Voice English Game!")
    level = input("Выбери уровень (easy, medium, hard): ").lower()
    
    if level not in words_by_level:
        print("❌ Уровень не найден. Начнем с easy.")
        level = "easy"

    score = 0
    words = words_by_level[level]

    for word in words:
        correct_answer = translations[word]
        print(f"\n--- Как переводится: {word.upper()}? ---")
        
        user_voice_text = record_and_recognize()
        
        if user_voice_text == correct_answer:
            print(f"✅ Правильно! (Ты сказал: {user_voice_text})")
            score += 1
        else:
            print(f"❌ Ошибка. Ты сказал: {user_voice_text}. Правильно: {correct_answer}")

    print(f"\n🏆 Игра окончена! Твой счет: {score}/{len(words)}")

if __name__ == "__main__":
    start_game()
