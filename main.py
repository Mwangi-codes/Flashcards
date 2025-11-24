class Flashcards:
    def __init__(self, word, meaning):
        self.word = word
        self.meaning = meaning
    def __str__(self):
        return self.word + ' ('+self.meaning+') '
    
flash = []
print("Welcome to the flashcard application")

while(True):
    word = input("Please enter the word you would like to add to The Flashcard: ")
    meaning = input("Enter the meaning of that word: ")
    
    flash.append(Flashcards(word, meaning))
    option = int(input("Enter 0, if you want to add another flashcard, otherwise enter 1: "))
    
    if(option):
        break
    
print("\nYour Flashcards")
for i in flash:
    print(">", i)