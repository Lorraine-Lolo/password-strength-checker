# CSE111 - W02 Passwords Project
# Author: Lorraine Marange
# CREATIVITY: I added a loop so the user can check many passwords
# until they type 'q' to quit, and I show the strength as a word
# like Weak, Medium and Strong instead of just a number.
LOWER=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
UPPER=["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
DIGITS=["0","1","2","3","4","5","6","7","8","9"]
SPECIAL=["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "[", "]", "{", "}", "|", ";", ":", "'", "\"", ",", ".", "<", ">", "?", "/", "\\","`", "~"]

def word_in_file(word,filename,case_sensitive=False):
    with open(filename, 'r', encoding='utf-8',errors='ignore') as file:
        for line in file:
            clean= line.strip()
            if case_sensitive:
                if word == clean:
                    return True
            else:
                if word.lower() == clean.lower():
                    return True
        return False
def word_has_character(word,character_list):
    for char in word:
        if char in character_list:
            return True    
    return False
def word_complexity(word):
    count= 0
    if word_has_character(word,LOWER):
        count= count + 1
    if word_has_character(word,UPPER):
        count= count + 1
    if word_has_character(word,DIGITS):
        count= count + 1
    if word_has_character(word,SPECIAL):
        count= count + 1
    return count  
def password_strength(password, min_length=10,strong_length=15):
    if word_in_file(password, "wordlist.txt", False):
        print("Password is a dictionary word and is not secure.")
        return 0
    if word_in_file(password, "toppasswords.txt", True):
        print("Password is a commonly used password and is not secure.")
        return 0
    if len(password) < min_length:
        print("Password is too short and is not secure.")
        return 1
    if len(password) > strong_length:
        print("Password is long, length trumps complexity this is a good password.")
        return 5
    complexity = word_complexity(password)
    return 1 + complexity

def main():
    print("Password checker - type q to quit")
    while True:
        p = input("Enter password: ")
        if p == "q":
            break
        s = password_strength(p, 10, 15)
        if s <= 2 :
            print(f"Strength: {s}/5 - Weak")
        elif s <= 4:
            print(f"Strength: {s}/5 - Medium")
        else:
            print(f"Strength: {s}/5 - Strong")
if __name__ == "__main__":
    main()