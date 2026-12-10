import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}
print('приветсвую тебя игре тренировка произношения на англиском')
print("у тебя будет слова на русском тебе нужно будет произнести на англиском")
level = input('easy medium hard: ')
if level == "easy":
    word = random.choice(words_by_level["easy"])
elif level == "medium":
    word = random.choice(words_by_level["medium"])
elif level == "hard":
    word = random.choice(words_by_level["hard"])
else:
     word = random.choice(words_by_level["easy"])
print(word)
translator = Translator()
translated = translator.translate(word, dest="en")
translate = translated.text

print("Говори...")
duration = 5
sample_rate = 44100
recording = sd.rec(
int(duration * sample_rate), # длительность записи в сэмплах
samplerate=sample_rate,      # частота дискретизации
channels=1,                  # 1 — это моно
dtype="int16")               # формат аудиоданных
sd.wait()  # ждём завершения записи
wav.write("output.wav", sample_rate, recording)
print("Запись завершена, теперь распознаём...")
recognizer = sr.Recognizer()
with sr.AudioFile("output.wav") as source:
    audio = recognizer.record(source)
try:
    text = recognizer.recognize_google(audio, language="en-US")
    recognized = text.lower()
    if translate ==  recognized:
        print("ты правильно перевёл")
    else:
        print("не получилос")
except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
    print("Не удалось распознать речь.")
except sr.RequestError as e:             # - если нет интернета или API недоступен
    print(f"Ошибка сервиса: {e}")


















