import re

# DATA AND CONTAINERS

# Wordlist:
# https://gist.github.com/cfreshman/8b92bc418b43096094cf5d1b0eea8f84#file-nyt-wordle-allowed-guesses-2026-03-06-txt

correct_letters = [None] * 5
incorrect_letters = [set() for i in range(5)]

letters = {}
# 'A': {'min_count': 1, 'max_count': 5},

possible_answers = []

def main():
    # INPUT

    print("Enter a 5-letter word and a sequence of matching colors: G - green, Y - yellow, B - black/gray")
    print("Example: POINT GYBYB")

    get_input()

    # WORDLIST SEARCH

    wordlist = load_wordlist()
    search_wordlist(wordlist)

    # PRINT RESULTS

    print("Possible answers:\n" + "\n".join(possible_answers))

def get_input():
    i = 1
    while True:
        example = input(f"Word {i}: ").split()

        # Input validation
        if len(example) != 2 or not all(i.isalpha() and len(i) == 5 for i in example):
            print("Invalid input. Example: POINT GYBYB")

        word = example[0].upper()
        color = example[1].upper()

        update_constraints(word, color)

        should_begin = input("Do you want to begin the search? (Y/N): ").upper()
        if should_begin == "Y":
            break
        i += 1

def update_constraints(word, color):
    # Green and yellow letters
    for letter in range(5):
        letter_key = word[letter]

        # Update position
        if color[letter] == "G":
            correct_letters[letter] = letter_key
        if color[letter] == "Y":
            incorrect_letters[letter].add(letter_key)

        # Update letter count
        if color[letter] == "G" or color[letter] == "Y":
            if letter_key in letters:
                letters[letter_key]["min_count"] += 1
            else:
                letters[letter_key] = {"min_count": 1, "max_count": 5}

    # Black/gray letters
    for letter in range(5):
        letter_key = word[letter]

        if color[letter] == "B":
            # Update position
            incorrect_letters[letter].add(letter_key)

            # Update letter count
            if letter_key in letters:
                letters[letter_key]["max_count"] = letters[letter_key]["min_count"]
            else:
                letters[letter_key] = {"min_count": 0, "max_count": 0}

def load_wordlist():
    with open("wordle-wordlist.txt") as file:
        return [line.strip().upper() for line in file]

def search_wordlist(wordlist):
    pattern = build_regex()
    regex = re.compile(pattern)

    for word in wordlist:
        if not re.match(regex, word): # Check regular expression
            continue
        for letter in letters: # Check for required/forbidden letters
            char_count = word.count(letter)
            if not letters[letter]["min_count"] <= char_count <= letters[letter]["max_count"]:
                continue

        possible_answers.append(word) # If all correct - add to list

def build_regex():
    regex_parts = []

    for c, i in zip(correct_letters, incorrect_letters):
        if c is not None:
            regex_parts.append(c) # Correct letters have priority
        else:
            incorrect_chars = "".join(i)
            if incorrect_chars:
                regex_parts.append(f"[^{incorrect_chars}]")
            else:
                regex_parts.append(".")

    # Build a regex expression - string
    return "^" + "".join(regex_parts) + "$"

if __name__ == "__main__":
    main()