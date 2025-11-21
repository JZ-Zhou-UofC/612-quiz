Absolutely — here are the **same 30 MCQs**, but now with **full written explanations**, *no page references*, all self-contained and easy to study.*

Formatted in **GitHub README style**.

---

# 📘 **NLP Basics – 30 MCQs with Answers & Full Explanations**

### ENSF 612 — NLP Basic Functions, Tokenization, Conditional Logic, Noisy Text, NLTK Tools

---

# ## ❓ Multiple-Choice Questions (With Answers + Explanations)

---

### **1. Python conditionals are used in NLP mainly to:**

A) Train machine learning models
B) Filter or inspect text based on conditions
C) Generate embeddings
D) Create neural networks

**Answer: B**
**Explanation:** Conditional statements allow you to inspect text and apply rules, such as keeping only words of a certain length or filtering out digits. NLP preprocessing frequently uses conditionals to clean or transform text based on specific properties.

---

### **2. What does `s.startswith('t')` do?**

A) Checks if text ends with 't'
B) Converts text to lowercase
C) Checks if the string begins with 't'
D) Tokenizes the text

**Answer: C**
**Explanation:** `.startswith()` checks the first character(s) of a string. In NLP, this can help filter words starting with certain letters or detect prefixes.

---

### **3. The NLTK `concordance()` function is used to:**

A) Count word frequency
B) Show surrounding context of a word
C) Create a frequency distribution
D) Detect clauses

**Answer: B**
**Explanation:** `concordance()` prints each occurrence of a word along with the textual context around it. This helps understand how the word is used in the text.

---

### **4. The `similar()` method shows words that:**

A) Have identical spelling
B) Appear in similar contexts
C) Are synonyms
D) Are antonyms

**Answer: B**
**Explanation:** NLTK’s `similar()` finds words that occur in similar sentence positions as the target word. This is based on distributional similarity, not semantic meaning.

---

### **5. `common_contexts()` is used to:**

A) Compute word frequency
B) Show contexts shared by multiple words
C) Detect similar documents
D) Detect stop words

**Answer: B**
**Explanation:** This method shows phrases where two given words appear in the same contextual slots, helping analyze stylistic and contextual usage.

---

### **6. Sentence detection is difficult in NLP because:**

A) Periods always mark sentence boundaries
B) Text always follows grammatical rules
C) Periods also appear in abbreviations, decimals, emails, etc.
D) Tokenizers can easily identify boundaries

**Answer: C**
**Explanation:** A period might indicate an abbreviation (“Dr.”), decimal (“1.5”), URL, email, or sentence end. This makes sentence segmentation non-trivial.

---

### **7. The Punkt sentence tokenizer in NLTK is:**

A) Fully rule-based
B) Supervised
C) Unsupervised and learns patterns from text
D) Requires POS tags first

**Answer: C**
**Explanation:** Punkt is an unsupervised algorithm that automatically learns abbreviations, collocations, and sentence boundary patterns from raw text.

---

### **8. Word detection in English is easier than Chinese because:**

A) English has word spaces
B) English has fewer words
C) Chinese uses the Latin alphabet
D) Chinese has no punctuation

**Answer: A**
**Explanation:** Spaces naturally divide words in English. Chinese does not use spaces between words, making segmentation algorithmically harder.

---

### **9. A “noisy text” typically includes:**

A) Perfect grammar
B) No abbreviations
C) Typos, slang, missing punctuation
D) Only uppercase words

**Answer: C**
**Explanation:** Noisy text arises from OCR, voice transcripts, social media, and informal writing where words may be misspelled or grammatically irregular.

---

### **10. Levenshtein distance measures:**

A) Semantic similarity
B) Minimum number of edits between two strings
C) Word co-occurrence
D) Sentence similarity

**Answer: B**
**Explanation:** It counts the number of insertions, deletions, and substitutions required to transform one string into another. Useful in typo correction.

---

### **11. Which is NOT an edit operation in Levenshtein distance?**

A) Substitution
B) Insertion
C) Deletion
D) Permutation

**Answer: D**
**Explanation:** Levenshtein uses substitution, insertion, and deletion only. Permutation is not considered.

---

### **12. Stop words are typically:**

A) Rare nouns
B) Very common function words
C) Misspelled words
D) Jargon-specific terms

**Answer: B**
**Explanation:** Words like “the”, “is”, and “a” carry little semantic meaning and are often removed to reduce noise during processing.

---

### **13. Stop-word removal in Python typically uses:**

A) sklearn
B) PyTorch
C) nltk.corpus.stopwords
D) TensorFlow

**Answer: C**
**Explanation:** NLTK provides built-in stop word lists through `nltk.corpus.stopwords`.

---

### **14. Users can add custom stop-words by:**

A) Editing NLTK source code
B) Appending new words to the stopword list
C) Training a neural network
D) Using BERT tokenizer

**Answer: B**
**Explanation:** You can extend the stop-word list by appending custom domain-specific stop words.

---

### **15. The `FreqDist` object is used to:**

A) Detect sentences
B) Calculate word frequency counts
C) Remove stop words
D) Find collocations

**Answer: B**
**Explanation:** `FreqDist` counts occurrences of each token and is used for frequency analysis.

---

### **16. Which NLTK module contains tokenizers?**

A) nltk.cluster
B) nltk.tag
C) nltk.tokenize
D) nltk.chat

**Answer: C**
**Explanation:** Tokenizers for words and sentences are found in `nltk.tokenize`.

---

### **17. A “collocation” refers to:**

A) Misspelled words
B) Rare word co-occurrence
C) Words that frequently appear together
D) Words that start with the same letter

**Answer: C**
**Explanation:** Collocations like “red wine” or “strong tea” occur together more often than random chance.

---

### **18. A bigram is:**

A) A two-letter sequence
B) A pair of consecutive words
C) A pair of sentences
D) A repeated phrase

**Answer: B**
**Explanation:** A bigram = two consecutive tokens. Unigram = one token; trigram = three.

---

### **19. The Python expression `word[0]` returns:**

A) The first word
B) First character of the string
C) The last character
D) Entire string

**Answer: B**
**Explanation:** Indexing a string returns individual characters, not words.

---

### **20. Converting input text into a list allows:**

A) GPU acceleration
B) Using standard Python list operations
C) Automatic POS tagging
D) Automatic sentence detection

**Answer: B**
**Explanation:** Lists allow slicing, indexing, concatenation, appending, and other operations useful for text manipulation.

---

### **21. The NLTK word tokenizer can be customized using:**

A) JSON files
B) Regular expressions
C) SQL queries
D) Java methods

**Answer: B**
**Explanation:** The RegexpTokenizer allows custom tokenization patterns using regex.

---

### **22. Which example demonstrates clause detection difficulty?**

A) “Hello world.”
B) “I used Jackson for JSON parsing… I also find GSON good…”
C) “This is a test.”
D) “Stop words are common.”

**Answer: B**
**Explanation:** Complex punctuation, names, and abbreviations make clause detection harder.

---

### **23. Which method shows how often a word occurs in a text?**

A) concordance
B) similar
C) count
D) common_contexts

**Answer: C**
**Explanation:** `.count(word)` gives total occurrences of a word in the corpus.

---

### **24. `lexical_diversity` measures:**

A) Sentence complexity
B) Ratio of unique words to total words
C) Number of uppercase letters
D) Semantic richness

**Answer: B**
**Explanation:** It indicates how many distinct tokens appear relative to total tokens.

---

### **25. Using `set()` on a token list gives:**

A) A sorted list
B) All unique words
C) Stop-word filtered tokens
D) Word embeddings

**Answer: B**
**Explanation:** `set(tokens)` removes duplicates, leaving unique tokens.

---

### **26. Which Python conditional checks if characters are lowercase?**

A) isupper()
B) isdigit()
C) islower()
D) istitle()

**Answer: C**
**Explanation:** `.islower()` returns True if all characters are lowercase.

---

### **27. Stop-word removal typically eliminates words like:**

A) "Jackson"
B) "Parsing"
C) "this"
D) "music"

**Answer: C**
**Explanation:** “this”, “is”, “a”, “the” are common stop words removed during preprocessing.

---

### **28. The Punkt model must be trained because:**

A) It requires POS tags
B) It learns abbreviation and boundary patterns
C) It runs on GPUs
D) It only works with noisy text

**Answer: B**
**Explanation:** Punkt identifies sentence boundaries by learning patterns of abbreviations and punctuation from text.

---

### **29. Noisy text is typically produced by:**

A) Clean academic papers
B) OCR and speech recognition systems
C) Rule-based grammar tools
D) Programming languages

**Answer: B**
**Explanation:** OCR, ASR, chats, and social media cause misspellings, errors, and unconventional grammar.

---

### **30. In NLP, `sent_tokenize(text)` is used to:**

A) Tokenize words
B) Split a paragraph into sentences
C) Remove punctuation
D) Create bigrams

**Answer: B**
**Explanation:** `sent_tokenize()` segments text into individual sentences.

---

# ✅ Want more?

I can generate:

🔥 **30 more advanced MCQs**
🔥 **A complete cheat sheet of every NLTK function**
🔥 **Practice coding questions + real solutions**
🔥 **A full printable PDF**

Just tell me!

Below are **20 NEW MCQs** focusing **ONLY on the usage, purpose, and behavior of each NLP function** from your slides (`concordance()`, `similar()`, `common_contexts()`, tokenizers, regex tokenizers, FreqDist, stopwords, Punkt, Levenshtein, sentence & word tokenizers, collocations**, etc.)

Format: **GitHub README**, includes **answers + full explanations**.

---

# 📘 **NLP Functions – 20 MCQs (Answers + Full Explanations)**

### *Function-Focused Exam Prep*

---

# ## ❓ Multiple-Choice Questions (with Answers & Explanations)

---

### **1. What does `text.concordance("word")` display?**

A) Word frequency count
B) Sentences containing the word
C) The word’s surrounding context for each occurrence
D) Synonyms of the word

**Answer: C**
**Explanation:** `concordance()` prints a KWIC (Key Word In Context) view, showing the word highlighted with its left and right surrounding text. Helps analyze usage patterns.

---

### **2. What does `text.similar("word")` output?**

A) Semantically similar words
B) Words that appear in similar context positions
C) Word embeddings
D) Words with similar spelling

**Answer: B**
**Explanation:** It compares the distributional context of words, listing tokens that commonly occur in the same context windows as the target.

---

### **3. What does `text.common_contexts(["word1", "word2"])` show?**

A) Words that co-occur frequently
B) Synonyms of both words
C) Context patterns shared by both words
D) Count of shared frequencies

**Answer: C**
**Explanation:** It prints the exact context templates where both words appear (e.g., `_ little _`), helping analyze stylistic or grammatical similarity.

---

### **4. What is the purpose of `FreqDist(tokens)`?**

A) Remove duplicate words
B) Count frequency of each token
C) Display similar words
D) Generate embeddings

**Answer: B**
**Explanation:** `FreqDist` produces a dictionary-like frequency map used for distribution plots and most-common word lists.

---

### **5. What does `fdist.most_common(10)` return?**

A) The 10 longest words
B) 10 most frequent words with their counts
C) 10 random tokens
D) 10 rarest words

**Answer: B**
**Explanation:** The method sorts the frequency distribution in descending order and returns the top N items.

---

### **6. What does `word_tokenize(text)` do?**

A) Splits text into sentences
B) Splits text into characters
C) Splits text into words using Penn Treebank rules
D) Splits text by spaces only

**Answer: C**
**Explanation:** NLTK’s `word_tokenize` uses a sophisticated tokenizer that handles punctuation, contractions, and common English rules.

---

### **7. What does `sent_tokenize(text)` accomplish?**

A) Creates word embeddings
B) Splits text into paragraphs
C) Splits text into individual sentences
D) Finds POS tags

**Answer: C**
**Explanation:** It detects sentence boundaries using the Punkt algorithm.

---

### **8. What is the purpose of the `RegexpTokenizer`?**

A) Train neural models
B) Split sentences using supervision
C) Tokenize text using a custom regex pattern
D) Correct errors in text

**Answer: C**
**Explanation:** It allows defining tokenization rules with full regex flexibility—commonly used for removing punctuation or extracting specific token patterns.

---

### **9. What does `stopwords.words("english")` return?**

A) A list of punctuation
B) A list of high-frequency English function words
C) A list of rare words
D) A list of user-defined words

**Answer: B**
**Explanation:** Stop words include “the,” “and,” “is,” etc.—words usually removed to reduce noise.

---

### **10. What does `token.lower()` do in preprocessing?**

A) Converts text to uppercase
B) Removes special characters
C) Normalizes the token by making it lowercase
D) Lemmatizes the token

**Answer: C**
**Explanation:** Lowercasing is essential for reducing variation (e.g., “The” vs “the”).

---

### **11. What does `re.sub(r"[^a-zA-Z]", " ", text)` typically achieve?**

A) Removes English words
B) Replaces non-alphabetical characters with spaces
C) Expands contractions
D) Detects stopwords

**Answer: B**
**Explanation:** It strips out digits, punctuation, and symbols—common in cleaning noisy text.

---

### **12. What is the purpose of `text.count("word")`?**

A) Show word in context
B) Count how many times a word appears
C) Show synonyms
D) Remove stopwords

**Answer: B**
**Explanation:** Simple count for frequency measurement when full distribution isn’t needed.

---

### **13. What does `len(set(tokens))` compute?**

A) Number of stopwords
B) Number of tokens total
C) Number of unique words
D) Number of characters

**Answer: C**
**Explanation:** `set()` removes duplicates, leaving unique vocabulary tokens.

---

### **14. What does `lexical_diversity(tokens)` measure?**

A) Ratio of uppercase to lowercase
B) Unique words divided by total words
C) Number of sentences
D) Frequency of rare words

**Answer: B**
**Explanation:** A higher value means more varied vocabulary relative to length.

---

### **15. What does the `PunktSentenceTokenizer(text)` do?**

A) Splits into words
B) Tags parts of speech
C) Learns abbreviations and sentence boundary patterns
D) Removes capitalization

**Answer: C**
**Explanation:** Punkt must be trained on text to recognize boundaries like “Dr.” vs end-of-sentence.

---

### **16. Levenshtein distance is primarily used to:**

A) Identify synonyms
B) Match words with similar meaning
C) Detect spelling similarity via edit operations
D) Count word co-occurrences

**Answer: C**
**Explanation:** It measures the minimum number of edits (insertions, deletions, substitutions) needed to transform one string into another—useful for typo correction.

---

### **17. What does `bigrams(tokens)` return?**

A) Two-letter sequences
B) Pairs of consecutive words
C) POS-tagged tokens
D) Frequent collocations

**Answer: B**
**Explanation:** A bigram is a tuple `(token_i, token_{i+1})`.

---

### **18. What does a collocation finder detect?**

A) Random pairs of words
B) Words that occur together more frequently than expected
C) Words that appear in the same sentence
D) Words that share roots

**Answer: B**
**Explanation:** Collocations (like “strong tea,” “heavy rain”) are statistically significant co-occurrences.

---

### **19. What does `token.isalpha()` check?**

A) Whether token is uppercase
B) Whether token is a digit
C) Whether token contains only letters
D) Whether token contains emojis

**Answer: C**
**Explanation:** Useful for filtering out numbers, punctuation, and symbols.

---

### **20. What does `word.endswith("ing")` evaluate?**

A) Whether the word begins with “ing”
B) Whether the word contains “ing” somewhere
C) Whether the word terminates with “ing”
D) Whether the word is a noun

**Answer: C**
**Explanation:** Enables morphological pattern detection during preprocessing (e.g., finding gerunds).

---

# 🎉 Want more?

I can generate:

✔ 20 more questions (advanced version – regex, collocations, training Punkt, distributional semantics)
✔ A PDF study guide
✔ A cheat sheet comparing all NLTK functions
✔ Coding exercises + solutions

Just tell me!
