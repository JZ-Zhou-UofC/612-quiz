Below are **30 MCQs** specifically tailored to the Spark ML Pipeline topic, **fully grounded** in your uploaded file *“12 - Spark ML.pdf”* .

This set focuses on:

* Transformers
* Estimators
* PipelineModel
* Featurization tools
* TF-IDF
* CountVectorizer
* HashingTF
* Parameter maps
* Hyperparameter tuning
* CrossValidator & TrainValidationSplit
* RDD vs DataFrame vs Dataset
* PySpark Architecture (Spark SQL, MLib, Core)

Formatted in **GitHub README style**, with **answers + explanations**.

---

# 📘 **Spark ML Pipelines — 30 MCQs (Answers + Explanations)**

Based on **12 – Spark ML.pdf** 

---

# ## ❓ Multiple Choice Questions

---

### **1. What is the function of a Transformer in Spark ML?**

A) Train the model
B) Convert one DataFrame into another using `transform()`
C) Tune hyperparameters
D) Split the dataset

**Answer: B**
**Explanation:** A Transformer takes a DataFrame as input and produces a new DataFrame via `transform()` (e.g., Tokenizer, HashingTF). 

---

### **2. What is the function of an Estimator?**

A) Write data to storage
B) Reduce dimensionality only
C) Fit on a DataFrame to produce a Transformer (Model)
D) Remove columns

**Answer: C**
**Explanation:** Estimators implement `fit()` → producing a Model, which is itself a Transformer. LogisticRegression is an Estimator. 

---

### **3. What does `Pipeline.fit()` produce?**

A) A Transformer
B) An Estimator
C) A PipelineModel
D) A ParamGrid

**Answer: C**
**Explanation:** A Pipeline is an Estimator; after `fit()`, it produces a PipelineModel (a Transformer containing fitted stages). 

---

### **4. What does a PipelineModel do at test time?**

A) Retrain all stages
B) Apply the stored sequence of Transformers using `transform()`
C) Recompute ParamMaps
D) Shuffle data

**Answer: B**
**Explanation:** A PipelineModel transforms test data exactly as training data, stage by stage. 

---

### **5. What is the function of Spark SQL in MLlib architecture?**

A) Tune models
B) Provide structured data access with Catalyst query optimization
C) Perform clustering
D) Execute GPU operations

**Answer: B**
**Explanation:** Spark SQL processes structured/semi-structured data with a cost-based optimizer. 

---

### **6. Which dataset type does PySpark ML primarily use?**

A) RDD
B) DataFrame
C) Tensor
D) JSON

**Answer: B**
**Explanation:** PySpark ML algorithms operate on DataFrames containing named columns. 

---

### **7. What is the function of Tokenizer in Spark ML?**

A) Remove stopwords
B) Split raw text into words
C) Build a vocabulary
D) Compute term weights

**Answer: B**
**Explanation:** Tokenizer is a Transformer that converts raw text into a list/array of words. 

---

### **8. What does HashingTF do?**

A) Remove punctuation
B) Convert tokens into hashed term-frequency vectors
C) Normalize vectors
D) Create inverse document frequencies

**Answer: B**
**Explanation:** HashingTF hashes each token to an index and computes TF vectors. 

---

### **9. What is the function of IDF?**

A) Split documents
B) Filter words
C) Compute inverse document frequency (Estimator) and produce an IDFModel
D) Hash tokens

**Answer: C**
**Explanation:** IDF is an Estimator that fits to produce an IDFModel, which transforms TF vectors → TF-IDF vectors. 

---

### **10. In CountVectorizer, what does `minDF` control?**

A) Minimum TF count
B) Maximum vocabulary size
C) Min number of documents a term must appear in
D) Minimum hash bucket

**Answer: C**
**Explanation:** `minDF` filters rare terms by document frequency. 

---

### **11. In CountVectorizer, what does `maxDF` do?**

A) Limits frequent words
B) Sets vocabulary size
C) Adjusts hashing depth
D) Expands Document Frequency

**Answer: A**
**Explanation:** Filters overly common terms (e.g., appearing in too many documents). 

---

### **12. In Spark ML, what does `ParamMap` represent?**

A) A loss function
B) A set of (parameter → value) pairs
C) A DataFrame schema
D) A trained model snapshot

**Answer: B**
**Explanation:** ParamMap overrides existing parameters of Estimators/Transformers. 

---

### **13. How do multiple algorithms in the same pipeline handle identical parameter names (e.g., `maxIter`)?**

A) They fail
B) They require renaming
C) ParamMap can specify values for each instance separately
D) Only one algorithm may use it

**Answer: C**
**Explanation:** ParamMap is instance-aware: you can specify lr1.maxIter and lr2.maxIter independently. 

---

### **14. What does a Pipeline stage consist of?**

A) Only Transformers
B) Only Estimators
C) Either a Transformer or an Estimator
D) Only ParamMaps

**Answer: C**
**Explanation:** Pipelines chain arbitrary sequences of Transformers + Estimators. 

---

### **15. During `Pipeline.fit()`, how are Estimator stages handled?**

A) They are skipped
B) They are run in parallel
C) They call `.fit()` producing a Model, which then transforms the DataFrame
D) They delete columns

**Answer: C**
**Explanation:** fit → produce model → transform → pass to next stage. 

---

### **16. Which type of operation is `transform()` according to the Spark ML definition?**

A) Stateless
B) Stateful
C) Multi-epoch
D) Distributed locking

**Answer: A**
**Explanation:** The slides explicitly state: Transformer.transform() and Estimator.fit() are stateless. 

---

### **17. In TF-IDF, what happens when a word appears in *all* documents?**

A) It gets a very high score
B) Its IDF becomes 1
C) Its IDF becomes 0 → low importance
D) Its TF becomes 0

**Answer: C**
**Explanation:** IDF = log(|D|+1 / (DF+1)); if DF = |D|, IDF is near 0. 

---

### **18. What is the function of Feature Extraction tools in MLlib?**

A) Cluster data
B) Extract numeric features from raw data
C) Train models
D) Save pipelines

**Answer: B**
**Explanation:** CountVectorizer, TF-IDF, Word2Vec extract features from raw text. 

---

### **19. What is Featurization NOT responsible for?**

A) Feature extraction
B) Feature scaling
C) Feature selection
D) Model evaluation

**Answer: D**
**Explanation:** Featurization deals with extraction + transformation + selection. Evaluation belongs to evaluators. 

---

### **20. Which component in Spark ML supports saving/loading models?**

A) Core
B) Pipeline
C) Persistence
D) GraphX

**Answer: C**
**Explanation:** Persistence saves ML models or entire pipelines. 

---

### **21. What is the first step in hyperparameter tuning?**

A) Build an Evaluator
B) Create ParamMaps
C) Split data into training and test datasets
D) Train cross-validator

**Answer: C**
**Explanation:** Step 1 in the diagram: split input into train/test. 

---

### **22. What does CrossValidator do?**

A) Train the best model only once
B) Evaluate each param combination across k folds
C) Skip param grid
D) Avoid refitting

**Answer: B**
**Explanation:** It evaluates average performance across K folds. 

---

### **23. What happens after CrossValidator picks the best paramMap?**

A) Training stops
B) It refits the Estimator on the entire dataset
C) It deletes all models
D) It only uses training fold

**Answer: B**
**Explanation:** Final model = best params fitted on full dataset. 

---

### **24. Compared to CrossValidator, TrainValidationSplit is:**

A) More accurate but more expensive
B) Less expensive but less reliable on small datasets
C) Used only for classification
D) Only available for RDDs

**Answer: B**
**Explanation:** TrainValidationSplit evaluates each paramMap once (vs k times). Less costly, less robust. 

---

### **25. In TrainValidationSplit, what does `trainRatio=0.75` mean?**

A) 75% training, 25% validation
B) 75% test
C) 75% hyperparameters
D) 75% tokens dropped

**Answer: A**
**Explanation:** Exactly matching slide description. 

---

### **26. In the Spark ML architecture, what does Spark Core handle?**

A) Hashing operations
B) Fault recovery, task dispatching, and I/O
C) GPU tensors
D) Schema inference only

**Answer: B**
**Explanation:** Spark Core manages cluster I/O + tasks + fault tolerance. 

---

### **27. What does MLib primarily provide?**

A) LLM training
B) ML algorithms re-implemented for distributed DataFrame operations
C) GPU acceleration
D) SQL optimization

**Answer: B**
**Explanation:** MLlib provides scalable ML algorithms over DataFrames. 

---

### **28. What is the purpose of GraphX in the Spark ecosystem?**

A) Tokenization
B) Graph analytics like traversal, pathfinding, clustering
C) Hyperparameter tuning
D) Data ingestion

**Answer: B**
**Explanation:** GraphX handles graph-parallel analytics. 

---

### **29. Which Spark abstraction supports Catalyst query optimization?**

A) RDD
B) DataFrame
C) Dataset only
D) GraphX

**Answer: B**
**Explanation:** Spark DataFrames use Catalyst optimizer (per slides). 

---

### **30. Which of the following ensures identical preprocessing for training and test data?**

A) HashingTF directly
B) RDD transformations
C) PipelineModel
D) ParamMap

**Answer: C**
**Explanation:** PipelineModel stores all fitted Transformers in order, ensuring consistent preprocessing. 

---

# 🎉 Want more?

I can generate:

🔥 Another 30 advanced Spark ML MCQs
🔥 20 code-based MCQs (look at code → pick correct output)
🔥 A full cheat sheet of every Spark ML function in the slides
🔥 Mock exam based only on pages you need

Just tell me!
Here are **20 NEW MCQs focused specifically on the *use of functions* in Spark ML**, all grounded in the uploaded file *“12 – Spark ML.pdf”* but **without requiring another upload**.

Same format:

✔ GitHub README
✔ Answers immediately
✔ Full explanations
✔ All questions focus on **function behavior** (fit, transform, ParamMap, HashingTF, IDFModel, CV, TVS, Tokenizer, CountVectorizer, VectorAssembler, etc.)

---

# 📘 **Spark ML — 20 Function-Focused MCQs (Answers + Explanations)**

### *Based on 12 – Spark ML.pdf*

---

# ## ❓ Multiple Choice Questions (with Answers + Explanations)

---

### **1. What does `Tokenizer.transform(df)` produce?**

A) A DataFrame with TF-IDF vectors
B) A DataFrame with a column of token arrays
C) A DataFrame with numerical labels
D) A model summary

**Answer: B**
**Explanation:** Tokenizer is a **Transformer**, so it applies `.transform()` to add a new column of tokens (array of strings).

---

### **2. What is the output of `HashingTF.transform(tokenDF)`?**

A) Word counts
B) One-hot encoded categories
C) Fixed-length hashed term-frequency vectors
D) Document frequencies

**Answer: C**
**Explanation:** HashingTF maps tokens to indices using hashing and generates TF feature vectors.

---

### **3. What does `IDF.fit(tfDF)` return?**

A) A Pipeline
B) A DataFrame
C) An IDFModel (a Transformer)
D) A ParamMap

**Answer: C**
**Explanation:** IDF is an **Estimator**, and `.fit()` creates an IDFModel which can then `.transform()` TF vectors.

---

### **4. What does `IDFModel.transform(tfDF)` compute?**

A) Hashing
B) Stop-word removal
C) TF–IDF weighted vectors
D) Principal components

**Answer: C**
**Explanation:** The IDFModel applies inverse document frequency weighting to TF vectors → TF-IDF.

---

### **5. What does `CountVectorizer.fit(df)` produce?**

A) Tokenized text
B) A vocabulary + CountVectorizerModel
C) Hash buckets
D) Normalized vectors

**Answer: B**
**Explanation:** CountVectorizer is an **Estimator**; it learns the vocabulary and outputs a CountVectorizerModel.

---

### **6. What does `CountVectorizerModel.transform(df)` do?**

A) Converts TF to TF-IDF
B) One-hot encodes categories
C) Converts input tokens into sparse count vectors
D) Removes stopwords

**Answer: C**
**Explanation:** It maps words to vocabulary indices and counts occurrences.

---

### **7. What does `StringIndexer.fit(df)` produce?**

A) A one-hot encoder
B) A StringIndexerModel
C) Tokenization rules
D) A dense vector

**Answer: B**
**Explanation:** StringIndexer is an Estimator → `.fit()` learns category → numeric index mapping.

---

### **8. What does `StringIndexerModel.transform(df)` output?**

A) One-hot vectors
B) Word embeddings
C) A new column of category indices
D) TF vectors

**Answer: C**
**Explanation:** It replaces categorical strings with numeric index labels.

---

### **9. What does `VectorAssembler.transform(df)` do?**

A) Trains a classifier
B) Combines multiple numeric columns into a single `features` vector
C) Generates TF-IDF
D) Encodes strings

**Answer: B**
**Explanation:** Used for ML models which require a single features column.

---

### **10. What is the function of `Pipeline(stages=[...])`?**

A) Executes training immediately
B) Stores an ordered list of Transformers and Estimators
C) Saves the model
D) Computes accuracy

**Answer: B**
**Explanation:** A Pipeline is an Estimator that sequences multiple steps.

---

### **11. What does `Pipeline.fit(trainDF)` produce?**

A) A DataFrame
B) A PipelineModel
C) A ParamGrid
D) A CrossValidator

**Answer: B**
**Explanation:** The fitted pipeline becomes a PipelineModel containing all learned Transformer stages.

---

### **12. What does `PipelineModel.transform(testDF)` apply?**

A) Only the last model
B) All learned transformations in order
C) Only scaling
D) Only HashingTF

**Answer: B**
**Explanation:** Test data is processed through the entire fitted chain (tokenization → hashing → TF-IDF → model prediction).

---

### **13. What does `ParamGridBuilder().addGrid(estimator.maxIter, [10, 20])` construct?**

A) A set of model predictions
B) A ParamMap containing multiple maxIter settings
C) A DataFrame
D) A new estimator

**Answer: B**
**Explanation:** It builds a grid of hyperparameters to test in CrossValidator or TrainValidationSplit.

---

### **14. What does `CrossValidator.fit(trainDF)` do?**

A) Fits only one model
B) Evaluates each param combination using k-fold CV and picks the best
C) Computes test error
D) Generates vectors

**Answer: B**
**Explanation:** CrossValidator trains and evaluates multiple models under different parameter combinations.

---

### **15. After CrossValidator selects the best parameters, what happens?**

A) Nothing
B) Only folds are evaluated
C) It retrains the best model on the full training set
D) It stops without training

**Answer: C**
**Explanation:** Final model = best paramMap re-fitted on complete training data.

---

### **16. What does `TrainValidationSplit(trainRatio=0.8)` control?**

A) How many features to drop
B) The proportion of data used for training vs validation
C) How many models to train
D) Maximum iterations

**Answer: B**
**Explanation:** TVS splits data into train/validation once (80/20 here).

---

### **17. What does a Spark `Evaluator` do?**

A) Creates the pipeline
B) Computes metrics such as accuracy, RMSE, or F1
C) Trains the model
D) Builds TF-IDF

**Answer: B**
**Explanation:** Evaluators score model predictions to choose best parameters.

---

### **18. What does `LogisticRegression.fit(df)` return?**

A) A vector
B) A DataFrame
C) A LogisticRegressionModel
D) A CrossValidator

**Answer: C**
**Explanation:** LogisticRegression is an Estimator → `.fit()` returns a model (Transformer).

---

### **19. What is the function of `model.predict` in Spark ML?**

A trick — Spark ML **does not use `.predict()`**.
Which statement is true?

A) Spark ML uses `.predict()` for predictions
B) Spark ML uses `.transform()` to produce predictions in a new column
C) Spark ML requires manual prediction
D) Spark ML uses `.run()`

**Answer: B**
**Explanation:** Predictions appear via `model.transform()` with a `prediction` column.

---

### **20. What does `model.save(path)` do?**

A) Saves the DataFrame
B) Saves the fitted model or PipelineModel to storage
C) Saves raw RDDs
D) Stores param grids

**Answer: B**
**Explanation:** MLlib supports model/pipeline persistence for deployment and later reuse.

---

# 🎉 Want more?

I can generate:

🔥 Another 20 advanced MCQs (math, TF-IDF internals, StorageLevel, hashing collisions)
🔥 A cheat sheet of every Spark ML function in the PDF
🔥 Code-based MCQs (look at code → choose output)

Just say: **“give me more”**
