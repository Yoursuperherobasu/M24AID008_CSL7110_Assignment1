# CSL7110 Assignment 1

Roll Number: M24AID008  
Name: Basu Singh  

---

## Q1 – Hadoop Setup
Hadoop was installed and configured successfully.
Java version used: OpenJDK 17

---

## Q2 – HDFS Operations
Created input directory.
Uploaded test file.
Verified using hdfs dfs -ls and hdfs dfs -cat.

---

## Q3 – Apache Spark Setup
Apache Spark 4.1.1 installed successfully.
Verified using spark-shell --version.

---

## Q4 – MapReduce WordCount
Implemented WordCount using:
- Mapper<Object, Text, Text, IntWritable>
- Reducer<Text, IntWritable, Text, IntWritable>

Successfully compiled and executed.
Output verified using:

hdfs dfs -cat /output_q4/part-r-00000

---

## Project Structure

src/
  WordCount.java
  WordCountFiltered.java

screenshots/
  (execution proof)


