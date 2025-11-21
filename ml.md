| Data Type       | Example                      | Correct Transformer                         |
| --------------- | ---------------------------- | ------------------------------------------- |
| **Raw text**    | "Stock rose due to earnings" | Tokenizer, StopWordsRemover, HashingTF, IDF |
| **Categorical** | "AAPL", "MSFT", "Finance"    | StringIndexer, OneHotEncoder                |
| **Numeric**     | 5.3, 17.8, 100               | Use directly or scale (StandardScaler)      |
Below is a **clean, well-structured, professional README-style study guide** you can save directly into your notes.
It explains **exactly how to process categorical data vs raw text** in Spark ML pipelines.

---

# 📘 **NLP + Categorical Feature Engineering in Spark ML**

### *A Complete Study Guide (README Format)*

This guide explains the correct way to process **raw text** and **categorical features** in Spark ML pipelines, including what each transformer does, when to use it, and common pitfalls.

---

# 📌 **1. Overview**

Machine learning models cannot work directly with:

* Raw text
* Categorical strings
* Mixed feature types

Therefore we transform them into **numerical feature vectors** using Spark ML transformers.

Spark ML has **two separate pipelines** depending on the type of data:

1. **Categorical Feature Pipeline**
2. **Text (NLP) Feature Pipeline**

It is critical not to mix them up.

---

# 📂 **2. Categorical Feature Pipeline**

Used for data like:

```
"AAPL", "MSFT", "red", "finance", "low-risk", "Canada"
```

These values represent **distinct non-numeric categories**.

### ✔️ **2.1. StringIndexer**

Converts category → numeric index.

Example:

| category | index |
| -------- | ----- |
| AAPL     | 0     |
| MSFT     | 1     |
| GOOG     | 2     |

Why?
Models cannot handle raw strings.

---

### ✔️ **2.2. OneHotEncoder**

Converts `index` → **one-hot sparse vector**, removing any false ordering.

Example:

```
index 0 → [1.0, 0.0]
index 1 → [0.0, 1.0]
index 2 → [0.0, 0.0] (Spark drops last column)
```

Why?

* Prevents model from thinking category 2 > category 0
* Allows model to assign a weight per category

---

### ✔️ **2.3. When to Use the Categorical Pipeline**

Use StringIndexer + OneHotEncoder when the column is:

* Non-numeric
* No meaningful order
* Represents categories

**Correct examples:**

| Column       | Good for Index + OneHot? |
| ------------ | ------------------------ |
| Country      | ✔️                       |
| Stock ticker | ✔️                       |
| Product type | ✔️                       |
| Weather type | ✔️                       |
| Color        | ✔️                       |

---

# ❌ **2.4. Common Mistakes**

### Do NOT use Tokenizer or TF-IDF on categorical data.

Wrong:

```
"AAPL" → ["AAPL"] → TF-IDF
```

This treats categories like documents → bad results.

---

# 📂 **3. Text Feature Pipeline (NLP)**

Used for **raw sentences**, reviews, descriptions, documents.

Example:

```
"The stock rose sharply due to strong earnings"
```

For raw text you use **NLP transformers**, not StringIndexer.

---

## ✔️ **3.1. Tokenizer**

Splits text into words.

```
"This stock rose" → ["This", "stock", "rose"]
```

---

## ✔️ **3.2. StopWordsRemover**

Removes common, meaningless words.

```
["This", "stock", "rose"] → ["stock", "rose"]
```

Improves signal-to-noise ratio.

---

## ✔️ **3.3. HashingTF or CountVectorizer**

Choose ONE:

### **HashingTF**

* Very fast
* No vocabulary needed
* Converts tokens → term frequency vector

### **CountVectorizer**

* Learns the vocabulary
* Better accuracy
* Produces TF vectors

---

## ✔️ **3.4. IDF (Inverse Document Frequency)**

Weights TF values to produce TF-IDF vectors.

Why?

* Rare words → more important
* Common words → less meaningful

TF-IDF is the standard for text classification.

---

# 🎯 **4. Choosing the Right Pipeline**

| Feature Type    | Example                  | Correct Transformers             |
| --------------- | ------------------------ | -------------------------------- |
| **Categorical** | "MSFT", "red", "finance" | StringIndexer → OneHotEncoder    |
| **Raw text**    | "The stock rose today"   | Tokenizer → StopWords → TF → IDF |
| **Numeric**     | 10.4, 58.0               | Use directly (or scale)          |

---

# ⚡ **5. Combined Pipeline Example**

Most real datasets contain **both** categorical and text features.

Example Spark pipeline:

```python
pipeline = Pipeline(stages=[
    # Categorical
    indexer,
    encoder,

    # Text NLP
    tokenizer,
    remover,
    hashingTF,
    idf,

    # Combine
    assembler,
    lr
])
```

Each branch processes **its own type of data**.

---

# 🚨 **6. Biggest Mistakes to Avoid**

❌ Tokenizing categorical data
❌ Applying TF-IDF to categorical labels
❌ Feeding raw text directly into a model
❌ Using StringIndexer on numeric columns
❌ Forgetting to remove stop words

---

# ⭐ **7. Summary (Print-Friendly)**

### **Categorical Data**

```
StringIndexer → OneHotEncoder
```

### **Text Data**

```
Tokenizer → StopWords → (HashingTF or CountVectorizer) → IDF
```

### **Numeric Data**

```
Use directly or scale.
```

### **Final Step**

```
VectorAssembler → ML Model
```

---

# 🎉 Ready for Study or Exam Use

This README-style study guide is complete, clean, and structured for:

* university exams
* Databricks assignments
* Spark ML projects
* interview prep

If you'd like, I can also generate:

📌 A PDF version
📌 A diagram/flowchart
📌 Practice exam questions
📌 Side-by-side comparison tables for all transformers
