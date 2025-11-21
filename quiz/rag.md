Below are **30 brand-new MCQs on RAG**, fully based on the concepts and diagrams in your **RAG on Databricks PDF** .

They follow your requested format:

✔ GitHub README
✔ Answer immediately
✔ Full explanation
✔ All content grounded in your file (RAG, Vector DB, embeddings, hallucinations, permissions, chunking, retrieval improvements, etc.)

---

# 📘 **Retrieval-Augmented Generation (RAG) — 30 MCQs (Answers + Explanations)**

### ENSF 612 — Based on *RAG on Databricks* Lecture

---

# ## ❓ Multiple Choice Questions

---

### **1. What is the main purpose of RAG?**

A) Make LLMs faster
B) Reduce training data
C) Give LLMs access to external information not in training
D) Replace vector databases

**Answer: C**
**Explanation:** Slides state that RAG augments LLMs by supplying external documents so they can answer questions they were **never trained on**. 

---

### **2. What problem does RAG primarily solve?**

A) Low GPU utilization
B) LLM hallucinations
C) Slow inference
D) Poor tokenization

**Answer: B**
**Explanation:** LLMs hallucinate when they don’t know an answer. RAG reduces hallucinations by supplying factual context. 

---

### **3. Why can’t LLMs answer questions about proprietary documents without RAG?**

A) They ignore PDFs
B) They cannot search the internet
C) They can’t access data not included during their fixed training
D) They strip metadata

**Answer: C**
**Explanation:** Training is fixed; RAG injects company-specific knowledge such as internal memos or project docs. 

---

### **4. In RAG, what is the extra step added on top of basic prompting?**

A) Compression
B) Retrieval
C) Random sampling
D) Token pruning

**Answer: B**
**Explanation:** RAG retrieves relevant documents and **augments the prompt** before sending it to the LLM. 

---

### **5. What does the image on page 7 illustrate?**

A) Data engineering pipeline
B) Training an LLM
C) LLM only vs. RAG application workflow
D) Real-time streaming system

**Answer: C**
**Explanation:** The diagram shows LLM-only vs RAG pipelines, including query → vector DB search → augmented query. 

---

### **6. What role does the vector database play in RAG?**

A) Stores model checkpoints
B) Optimizes token sequences
C) Stores embedding vectors for retrieval
D) Removes duplicates

**Answer: C**
**Explanation:** Vector DBs store numerical representations of documents and return the most similar vectors. 

---

### **7. What does an embedding model generate?**

A) Images
B) Word frequencies
C) Numerical vectors representing meaning
D) SQL queries

**Answer: C**
**Explanation:** Embedding models convert text into dense vectors that encode semantic meaning. 

---

### **8. Why does RAG use vector similarity instead of keyword search only?**

A) It is cheaper
B) It captures semantic meaning
C) It requires no preprocessing
D) It avoids tokenization

**Answer: B**
**Explanation:** Slides highlight that vectors represent meaning, enabling meaning-based search. 

---

### **9. Which step is required before storing text in a vector DB?**

A) Convert to JSON
B) Chunk the document
C) Translate it
D) Compress all text

**Answer: B**
**Explanation:** The PDF shows document → chunks → embedding model → vector DB. Chunking is essential. 

---

### **10. Why do we chunk documents?**

A) Embedding models accept only short inputs
B) To increase token count
C) To slow down retrieval
D) To fix hallucinations

**Answer: A**
**Explanation:** Embedding models have maximum context lengths; chunking allows long documents to be embedded. 

---

### **11. What is a key benefit of RAG regarding up-to-date information?**

A) It trains the LLM
B) It bypasses token limits
C) It provides recent documents beyond model training date
D) It downloads the internet

**Answer: C**
**Explanation:** RAG solves the “frozen-in-time” limitation of LLMs. 

---

### **12. Which of the following is an example of hallucination shown in the slides?**

A) Wrong CLI version for Databricks
B) Incorrect JSON parsing
C) Wrong SQL syntax
D) Stopped responding

**Answer: A**
**Explanation:** Page 4 shows LLM invented a Databricks CLI version (1.10.0) that doesn’t exist. 

---

### **13. What is the primary role of Vector Search?**

A) To compress chunks
B) To find relevant text using embedding similarity
C) To rank LLM outputs
D) To remove duplicates

**Answer: B**
**Explanation:** Vector Search retrieves the most relevant vectors matching the query vector. 

---

### **14. Why does a RAG system check permissions before retrieving data?**

A) Reduce cost
B) Enforce access control
C) Improve similarity search
D) Enable fine-tuning

**Answer: B**
**Explanation:** Page 7 diagram includes “Checks Permissions”—RAG supports fine-grained access rights. 

---

### **15. What output does the LLM receive in a RAG system?**

A) Query only
B) Documents only
C) Query + retrieved context
D) Summaries only

**Answer: C**
**Explanation:** Augmented prompt = original question + relevant retrieved chunks. 

---

### **16. Which RAG benefit is emphasized regarding security?**

A) Encrypts vectors
B) Allows LLM to answer only within user permissions
C) Prevents model drift
D) Trains user profiles

**Answer: B**
**Explanation:** Slides mention fine-grained access control; RAG retrieves only permitted sources. 

---

### **17. Why do we need embedding models for both documents and user queries?**

A) To normalize them
B) To ensure identical lengths
C) To compare their meaning mathematically
D) To reduce cost

**Answer: C**
**Explanation:** Retrieval works by comparing embeddings in the same vector space. 

---

### **18. Which of the following is NOT listed as a RAG benefit?**

A) Access to unpublished proprietary data
B) Eliminating hallucinations entirely
C) Up-to-date information
D) Better accuracy

**Answer: B**
**Explanation:** RAG reduces hallucinations but cannot eliminate them entirely. 

---

### **19. Which advanced retrieval technique combines keyword & vector search?**

A) Reranking
B) Hybrid search
C) Context windowing
D) Chunk expansion

**Answer: B**
**Explanation:** The improvements list includes “Hybrid search: blends keyword with vector search.” 

---

### **20. What does “reranking” mean in RAG retrieval?**

A) Sorting chunks alphabetically
B) Using a secondary model to reorder retrieved candidates
C) Deleting low-rank vectors
D) Compressing embeddings

**Answer: B**
**Explanation:** A second model repredicts relevance to improve output ranking. 

---

### **21. Why might a RAG system use summarized text comparison?**

A) To reduce token size and improve efficiency
B) To inflate context
C) To avoid chunking
D) To skip vector search

**Answer: A**
**Explanation:** Summaries generate smaller embeddings, improving matching speed. 

---

### **22. What is contextual chunk retrieval?**

A) Returning all chunks randomly
B) Returning only the matching chunk without neighbors
C) Adding neighboring chunks to provide more context
D) Removing document metadata

**Answer: C**
**Explanation:** Including surrounding chunks gives LLM fuller context to answer correctly. 

---

### **23. Why is prompt refinement useful in RAG?**

A) It reduces hallucinations in vector DB
B) It rewrites the query to improve retrieval
C) It trains embeddings
D) It chunks documents

**Answer: B**
**Explanation:** A language model refines the search query to better reflect intent. 

---

### **24. Domain-specific tuning of embedding models helps because:**

A) Reduces embedding size
B) Improves retrieval accuracy for specialized fields
C) Removes proprietary data
D) Blocks ambiguous queries

**Answer: B**
**Explanation:** Fine-tuned embedding models better capture domain semantics. 

---

### **25. What is stored in the vector database besides vectors?**

A) Token limits
B) Cost logs
C) Metadata + permission rules
D) LLM outputs

**Answer: C**
**Explanation:** Vector DBs store vectors, metadata, and permission policies. 

---

### **26. Why might a RAG system need regular updates from outside sources?**

A) Vector DBs expire
B) To keep retrieved content fresh and current
C) LLM cannot store vectors
D) To reduce memory

**Answer: B**
**Explanation:** Diagram shows “Regularly Updated From Outside Sources” feeding into vector DB. 

---

### **27. What causes LLM hallucination in the slide example?**

A) Training data corruption
B) No retrieval context was provided
C) Too large chunk size
D) Use of embeddings

**Answer: B**
**Explanation:** The LLM invented answers when asked without documentation (LLM-only). 

---

### **28. Which of the following is NOT required for a RAG system?**

A) LLM
B) Embedding model
C) Vector similarity search
D) Fine-tuning the base LLM

**Answer: D**
**Explanation:** RAG works without fine-tuning the LLM; it relies on retrieval + prompt augmentation. 

---

### **29. A vector representing meaning is known as a:**

A) Keyword index
B) Semantic vector
C) Reverse index
D) Metadata key

**Answer: B**
**Explanation:** Embeddings encode semantic meaning into dense numerical vectors. 

---

### **30. RAG improves accuracy because:**

A) It replaces the LLM
B) It retrieves relevant factual references
C) It forces the model to respond slower
D) It trains the LLM with embeddings

**Answer: B**
**Explanation:** RAG augments the prompt with relevant external documents, improving correctness and reducing hallucinations. 

---

# 🎉 Want me to generate another 30?

I can also produce:

🔥 **30 advanced MCQs: vector DB internals, chunk size tradeoffs, retrieval algorithms**
🔥 **30 Databricks-specific RAG MCQs**
🔥 **Coding-style RAG MCQs (embedding pipelines, queries, vector search APIs)**
🔥 **A full RAG study cheat sheet (steps + diagrams)**

Just say: **“give me more”**
Below are **20 NEW MCQs**, each focusing **specifically on the use of functions, components, and sub-systems inside a RAG pipeline** as described in your **RAG-on-Databricks PDF** (embedding functions, chunking functions, retrieval functions, similarity functions, reranking functions, permission checks, query refinement, etc.).

Format: **GitHub README**, **answers immediately**, **full explanations**.

---

# 📘 **RAG — 20 Function-Focused MCQs (Answers + Explanations)**

### *Based on your RAG on Databricks PDF*

---

# ## ❓ Multiple Choice Questions

---

### **1. What is the primary function of an embedding model in RAG?**

A) Summarize documents
B) Convert text into numerical meaning vectors
C) Execute SQL queries
D) Perform RNN-based generation

**Answer: B**
**Explanation:** Embedding functions transform both documents and user queries into vectors so similarity search can occur in a shared semantic space.

---

### **2. The function of “chunking” in RAG is to:**

A) Compress data
B) Split long documents into manageable text pieces
C) Remove irrelevant sentences
D) Convert PDFs to embeddings directly

**Answer: B**
**Explanation:** Chunking ensures text fits into embedding model limits and improves retrieval granularity.

---

### **3. The function of “vector similarity search” is to:**

A) Alphabetically sort documents
B) Find text with similar meaning to the query embedding
C) Detect duplicates
D) Identify sentiment

**Answer: B**
**Explanation:** Similarity search computes distances between query vectors and stored document vectors to return the most relevant chunks.

---

### **4. What is the function of “query → embedding(vectorize)” step?**

A) Create metadata
B) Convert user input into a vector for similarity comparison
C) Tokenize the query only
D) Generate keywords

**Answer: B**
**Explanation:** Both the corpus and the query must be embedded to compare their semantic distance.

---

### **5. In RAG, what is the function of "augmentation"?**

A) Lowering token count
B) Adding retrieved relevant chunks into the prompt
C) Splitting queries
D) Fine-tuning the embedding model

**Answer: B**
**Explanation:** Augmented prompt = user query + top retrieved chunks → fed into the LLM.

---

### **6. What does “permission check” function do in RAG?**

A) Remove empty chunks
B) Determine which documents a user is allowed to retrieve
C) Convert embeddings to JSON
D) Filter vectors by size

**Answer: B**
**Explanation:** RAG enforces access control by retrieving only documents the user has rights to view.

---

### **7. What is the function of hybrid search?**

A) To mix embeddings with SQL
B) Combine keyword-based search with vector similarity search
C) Remove noisy chunks
D) Train embeddings

**Answer: B**
**Explanation:** Hybrid search adds lexical filtering on top of semantic similarity for more accurate retrieval.

---

### **8. What is the role of the function “rerank retrieved chunks”?**

A) Generate synthetic text
B) Reorder top-N documents using a secondary model for better accuracy
C) Delete irrelevant chunks
D) Normalize embeddings

**Answer: B**
**Explanation:** After vector search, a reranker (often a cross-encoder) re-evaluates relevance more deeply.

---

### **9. What is the purpose of summarization before creating embeddings?**

A) Expand chunk size
B) Reduce context for faster retrieval
C) Improve embedding model performance by condensing important information
D) Remove metadata

**Answer: C**
**Explanation:** Summaries reduce noise and yield more meaningful embeddings when documents are very long.

---

### **10. The function of "contextual chunk retrieval" is to:**

A) Retrieve only the single top chunk
B) Include nearby chunks to provide broader context
C) Collapse all chunks into one
D) Remove chunk metadata

**Answer: B**
**Explanation:** Including neighboring chunks prevents cutting off context mid-thought, improving LLM accuracy.

---

### **11. Why does the embedding function need consistent dimensionality?**

A) To save memory
B) So all vectors can be mathematically compared
C) To support JSON output
D) Because LLMs require it

**Answer: B**
**Explanation:** All vectors must lie in the same vector space for similarity metrics like cosine distance to work.

---

### **12. The function of a "query rewriting model" in RAG is to:**

A) Expand token count
B) Rewrite user queries for more accurate retrieval
C) Create embeddings
D) Format the output

**Answer: B**
**Explanation:** Query refinement improves retrieval by reformulating ambiguous or overly vague user questions.

---

### **13. What is the function of a “metadata filter” in RAG?**

A) Modify chunk size
B) Restrict retrieval to specific categories or tags
C) Compress embeddings
D) Train vector search

**Answer: B**
**Explanation:** Metadata filters exclude irrelevant sources (e.g., only retrieve documents from "Finance" folder).

---

### **14. The function of LLM in RAG is mainly to:**

A) Perform semantic search
B) Generate the final answer from augmented context
C) Chunk documents
D) Embed text

**Answer: B**
**Explanation:** In RAG, retrieval supplies facts; the LLM uses them to generate responses.

---

### **15. What is the function of the “embedding similarity metric”?**

A) Translate embeddings
B) Compute vector closeness (cosine, dot-product, etc.)
C) Extract keywords
D) Remove duplicates

**Answer: B**
**Explanation:** Similarity metrics determine how close two embeddings are in meaning.

---

### **16. Why would a RAG system use "vector index refresh"?**

A) To delete old tokens
B) To rebuild embedding index when documents update
C) To train a new LLM
D) To compress vectors

**Answer: B**
**Explanation:** When documents change, embeddings must be regenerated and index must be refreshed to maintain accuracy.

---

### **17. What function does chunk overlap provide?**

A) Adds redundancy
B) Ensures important sentences are not cut off between chunks
C) Reduces retrieval cost
D) Avoids embedding generation

**Answer: B**
**Explanation:** Overlap preserves context continuity, especially at chunk boundaries.

---

### **18. What does a “semantic filter” function do?**

A) Removes irrelevant results based on meaning
B) Ensures perfect spelling
C) Converts embeddings
D) Tokenizes the query

**Answer: A**
**Explanation:** Semantic filters reject chunks that are vector-close but contextually irrelevant.

---

### **19. The function of "document ingestion pipeline" in RAG is to:**

A) Train embedding models
B) Convert raw documents → chunks → embeddings → vector DB
C) Serve LLM inference
D) Generate runnable code

**Answer: B**
**Explanation:** Ingestion pipelines create the structured retrieval-ready dataset.

---

### **20. What function does “augmented prompt construction” serve?**

A) Compress the LLM output
B) Create the final combined prompt containing retrieved evidence
C) Tokenize inputs
D) Train models

**Answer: B**
**Explanation:** The augmented prompt is the final product of RAG retrieval; it is fed into the LLM to generate an answer grounded in real documents.

---

# 🎉 Want more?

I can generate:

🔥 20 advanced RAG algorithm MCQs
🔥 30 Databricks vector search API MCQs
🔥 20 scenario-based RAG debugging MCQs
🔥 A full RAG cheat sheet (functions + diagrams + workflows)

Just say: **“give me more”**
