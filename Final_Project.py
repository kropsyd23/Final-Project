"""
Final Project
Author: Sydney Kropf
Date: 2025 December 5
"""

import tkinter
import urllib.request
from collections import Counter
import string

root = tkinter.Tk()

# create input field for searching by book name
entry_title = tkinter.Entry(root)
entry_title.pack()
entry_title.insert(0, "Search book name")

# create input field for searching by the book URL
entry_url = tkinter.Entry(root)
entry_url.pack()
entry_url.insert(0, "Search book URL")

# create a way to display the top 10 most used words
label_output = tkinter.Label(root, text = '')
label_output.pack()

def function_button_url():
    'Gets a list of the 10 most used words from the URL of the specified book.'

    url = entry_url.get()

    try:
        # get the book of the specified URL
        book = urllib.request.urlopen(url)
        # convert it to text that can be parsed
        text = book.read().decode().lower()

        # words will contain a list of all words in the book
        words = []

        # text = string of text we need to break into words
        text = text.strip()
        filtered = text.split()

        # filter through each item in list to get only the words, and then remove punctuation
        for word in filtered:
            # get rid of punctuation
            new_word = ''
            for letter in word:
                if letter.isalpha():
                    new_word += letter

            # filter out everything that has a length of 0
            if len(new_word) > 0:
                words.append(new_word)

        # create a dictionary that will keep track of words with the number of times they occur
        counts = {}
        for word_original in words:
            already_there = False
            for word_counts in counts:
                if word_counts == word_original:
                    already_there = True
                    counts[word_original] += 1

            if already_there == False:
                counts[word_original] = 1

        # make a list that gets the words with the 10 highest counts
        highest_words = []
        n = 0
        while n < 10:
            highest_word = ''
            for word in counts:
                max = 0
                if counts[word] >= max:
                    highest_words.append(word)
                    highest_word = word
            counts[highest_word] = 0
            n += 1

        # update the text showing the results for the 10 most frequently counted words
        text_result = ''
        for word in highest_words:
            text_result += word + ", "
        label_output.config(text = text_result)

    except Exception as e:

        label_output.config(text = "error")


button = tkinter.Button(root, text="Get Top Words", command=function_button_url)
button.pack(pady=5)

root.mainloop()

# Test book: https://www.gutenberg.org/cache/epub/37106/pg37106.txt