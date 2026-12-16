def analyze(text):
    words = text.lower().split()
    counts = {}
    longest = words[0]

    for word in words:
        counts[word] = counts.get(word, 0) + 1
        if len(word) > len(longest):
            longest = word

    print(f"Words: {len(words)}")
    print(f"Longest word: {longest}")
    print("Counts:", counts)

analyze("Bu yil qish sovuq keldi lekin bu yil qor kam")
