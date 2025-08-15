
text = """ Python is a great language. Python is easy to learn, 
python helps to create lot of cool projects. Python can be used to do many projects
It is mandetory to learn python. Without python you cannot learn ML
"""
# step1: convert the text to lowercase 
text = text.lower()
# step2: remove the punctuation from the texts so that only letters numbers are available.
clean_text = ""
for char in text:
    if char.isalnum() or char.isspace():
        clean_text += char

# Step3: split into words
words = clean_text.split()

# Step4: Count frequencies manually
word_counts = {}
for word in words:
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

# Step5: Display results
for word, count in word_counts.items():
    print(f"{word}: {count}")