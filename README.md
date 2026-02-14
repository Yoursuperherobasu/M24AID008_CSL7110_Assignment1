# CSL7110 – Assignment 1

**Name:** Basu Singh  
**Roll No:** M24AID008  
**Course:** CSL7110 – Big Data Analytics

---

## Repository Structure

```
CSL7110_Assignment1/
│
├── src/                          # Hadoop MapReduce Java programs
│   ├── WordCount.java
│   ├── WordCountFiltered.java
│   ├── Q5_WordCountClean.java
│   ├── Q6_WordCountReduceOnly.java
│   ├── Q9_WordCountTime.java
│   ├── q5_wordcount.jar
│   └── q9_wordcount.jar
│
├── spark/                        # PySpark Programs
│   ├── Q11_TFIDF_Similarity.py
│   └── Q12_Author_Influence.py
│
├── D184MB/                       # Book dataset for Spark (Q11, Q12)
│   └── *.txt
│
├── 200.txt                       # Sample input file for Hadoop
├── M24AID008_CSL7110_Assignment1.docx
├── M24AID008_CSL7110_Assignment1.pdf
└── README.md
```

---

## Assignment Overview

This assignment covers practical implementation of:

- **Hadoop MapReduce** (WordCount variations)
- Custom filtering and reducer logic
- Performance comparison
- **Spark** DataFrame operations
- TF-IDF feature extraction
- Cosine similarity between documents
- Author influence analysis using Spark

---

## Hadoop (MapReduce) Implementation

The `src/` folder contains Java programs implementing:

- Basic WordCount
- Filtered WordCount
- Mapper + Reducer customization
- Reduce-only logic
- Execution time measurement

Each program was compiled and executed using Hadoop, and screenshots are included in the assignment report.

---

## Spark Implementation

The `spark/` folder contains:

**Q11 – TF-IDF & Document Similarity**
- Tokenization and stop-word removal
- TF-IDF feature generation
- Vector normalization
- Cosine similarity calculation between books

**Q12 – Author Influence Analysis**
- Extraction of metadata (author and release year)
- DataFrame joins
- Aggregation and sorting
- Display of top influential authors

All outputs and explanations are included in the final report.

---

## Technologies Used

- Hadoop MapReduce (Java)
- Apache Spark (PySpark)
- Spark MLlib
- VS Code
- Git & GitHub

---

## Notes

- All screenshots and theoretical explanations are present in the PDF submission.
- Q11 and Q12 use the `D184MB/` dataset. Place the dataset in the project root before running.
- **PDF, Word document, 200.txt, and D184MB/** are kept locally (exceed GitHub free storage). Available upon request or via course submission.

---

## Submission Files

| File | Description |
|------|-------------|
| Source Code | Java & Python programs in `src/` and `spark/` |
| Spark Scripts | Q11, Q12 in `spark/` |
| Final Report | PDF document |
| Supporting Document | Word document |

---

## Execution

Programs can be executed by placing the dataset in the appropriate directory and running through Hadoop or Spark locally.
