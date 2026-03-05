import time
import random

sentences = [
    "Python is easy to learn",
    "Practice makes perfect",
    "Coding improves problem solving skills",
    "Never give up keep trying",
    "Data engineering is fun and powerful"
]

print("=== Typing Speed Game ===")
print("Type the sentence exactly as shown\n")

sentence = random.choice(sentences)

print("Sentence:")
print(sentence)

input("\nPress Enter when ready ")

start_time = time.time()

typed = input("\nStart typing: \n")

end_time = time.time()

time_taken = end_time - start_time

words = len(sentence.split())
wpm = (words / time_taken) * 60

print("\n Result")
print(f"Time taken: {round(time_taken, 2)} seconds")
print(f"Typing Speed: {round(wpm, 2)} WPM")

if typed == sentence:
    print("Accuracy: 100% ")
    
else:
    print("Accuracy: Mistakes found ")