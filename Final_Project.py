"""
Final Project
Author: Sydney
Date: 2025 December 5

This project allows users to search by URL or book title. If the book title is in the local database,
it returns its top 10 most frequent words. Otherwise, the user can enter the URL of the book and the
top 10 most frequent words will get added to the database.
"""

import tkinter
import urllib.request
import sqlite3

root = tkinter.Tk()

# create an input field for searching by book name
entry_title = tkinter.Entry(root)
entry_title.pack()
entry_title.insert(0, "Search book name")

# create an input field for searching by the book URL
entry_url = tkinter.Entry(root)
entry_url.pack()
entry_url.insert(0, "Search book URL")

# create a way to display output
label_output = tkinter.Label(root, text = '')
label_output.pack()

# create books database
con = sqlite3.connect('books.db')
cur = con.cursor()
# create Titles table that contains a primary id for each book, the url, and the title
cur.execute("""CREATE TABLE IF NOT EXISTS Titles (id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                 url TEXT,
                                                 title TEXT)""")
# create Frequencies table that contains a primary id for each word, the id associated with that book,
# the word we're interested in, the number of times that word appears, how frequent that word is relative
# to other words, and a foreign key to link the Titles id with id_book
cur.execute("""CREATE TABLE IF NOT EXISTS Frequencies (id INTEGER PRIMARY KEY AUTOINCREMENT,
                                                       id_book INTEGER,
                                                       word TEXT,
                                                       frequency INTEGER,
                                                       frequency_ranking INTEGER,
                                                       FOREIGN KEY (id_book) REFERENCES Titles (id))""")

def button_title():
    'The button that searches the local database for book titles'
    title_specified = entry_title.get()
    title_specified = title_specified.lower()

    # search Titles for the specified title
    cur.execute("SELECT id FROM Titles WHERE title = ?", (title_specified,))
    row = cur.fetchone()

    # if the row exists (the title is already in the database)
    if row:
        book_id = row[0]
        # get words for this book associated with this id
        cur.execute("""SELECT word, frequency, frequency_ranking FROM Frequencies WHERE id_book = ?""", (book_id,))
        words_list = cur.fetchall()

        # print top 10 most frequent words
        print("Top words for ", title_specified, ": ", sep = '', end = '')
        for word, frequency, rank in words_list:
            print(word, ' ', sep = '', end = '')
    else:
        print("This book is not already in the database. Please try searching by its URL.")

def button_url():
    'The button that searches Project Gutenberg for that title and adds it to the local database'
    url_specified = entry_url.get()

    # get the book of the specified URL
    book_text_object = urllib.request.urlopen(url_specified)
    # convert it to text that can be parsed
    book_text_string = book_text_object.read().decode('utf-8').lower()

    # get the title of the book
    start_index = book_text_string.find("*** start of the project gutenberg ebook ")
    # loop until you get to a star signifying the end
    reached_end = False
    i = start_index + len("*** start of the project gutenberg ebook ")
    remaining = book_text_string[i:]
    j = remaining.find(" ***")
    title_specified = remaining[:j].strip()

    # text_list_filtered = list of strings of all words (includes copyright parts)
    text_list = book_text_string.strip().split()

    # words_list is a list of all words in the book
    words_list = []

    # filter through each item in list to get only the words, and then remove punctuation
    for word in text_list:

        # get rid of punctuation
        new_word = ''
        reached_end = False
        for letter in word:
            if letter.isalpha():
                new_word += letter

        # filter out everything that has a length of 0
        if len(new_word) > 0:
            words_list.append(new_word)

    # create a dictionary that will keep track of words with the number of times they occur
    counts_dictionary = {}
    for word_original in words_list:
        already_there = False
        for word_counts in counts_dictionary:
            if word_counts == word_original:
                already_there = True
                counts_dictionary[word_original] += 1

        if already_there == False:
            counts_dictionary[word_original] = 1

    # make a list that gets the words with the 10 highest counts
    highest_words_list = []
    n = 0
    while n < 10:
        highest_word = ''
        max = 0
        for word in counts_dictionary:
            if word != 'our' and word != 'that' and word != 'to' and word != 'with' and word != 'by' and word != 'is' and word != 'are' and word != 'the' and word != 'of' and word != 'and' and word != 'in' and word != 'a' and word != 'or' and word != 'you' and word != 'for' and word != 'this' and word != 'at' and word != 'he' and word != 'she':
                if counts_dictionary[word] >= max:
                    highest_word = word
                    max = counts_dictionary[word]
        highest_words_list.append(highest_word)
        counts_dictionary[highest_word] = 0
        n += 1
    print(highest_words_list)

    cur.execute("SELECT id FROM Titles WHERE title = ?", (title_specified,))
    row = cur.fetchone()
    # if it exists already
    if row:
        # do nothing because we don't need to update the database since it exists already
        pass
    else:
        cur.execute("INSERT INTO Titles (url, title) VALUES (?, ?)", (url_specified, title_specified))
        book_id = cur.lastrowid
        frequency_ranking = 1
        for word in highest_words_list:
            frequency = counts_dictionary[word]
            cur.execute("INSERT INTO Frequencies (id_book, word, frequency, frequency_ranking) VALUES (?, ?, ?, ?)", (book_id, word, frequency, frequency_ranking))
            frequency_ranking += 1
    con.commit()


# create a button for searching by book title
button_title = tkinter.Button(text = "Search book title", command = button_title)
button_title.pack(pady = 5)

# create a button for searching by book URL
button_url = tkinter.Button(text = "Search book URL", command = button_url)
button_url.pack(pady = 5)

# begin main loop through Tkinter
root.mainloop()

con.commit()
con.close()

# Little Women: https://www.gutenberg.org/cache/epub/37106/pg37106.txt
# Declaration of Independence: https://www.gutenberg.org/cache/epub/1/pg1.txt