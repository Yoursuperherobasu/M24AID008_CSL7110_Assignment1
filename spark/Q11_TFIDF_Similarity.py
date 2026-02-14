from pyspark.sql import SparkSession
from pyspark.sql.functions import split, lower, input_file_name, col
from pyspark.ml.feature import StopWordsRemover, HashingTF, IDF, Normalizer
from pyspark.ml.linalg import Vectors
from pyspark.sql.functions import udf
from pyspark.sql.types import DoubleType
import numpy as np



spark = SparkSession.builder \
    .appName("TFIDF_Book_Similarity") \
    .getOrCreate()



# Load Dataset

books_df = spark.read.text("file:///Users/basusingh/Desktop/CSL7110_Assignment1/D184MB/*.txt") \
    .withColumn("file_name", input_file_name())

print("\nLoaded Data:")
books_df.show(5, truncate=False)



#  Text Preprocessing


# Convert to lowercase and tokenize
words_df = books_df.withColumn(
    "words",
    split(lower(col("value")), r"\W+")
)

# Remove stop words
remover = StopWordsRemover(inputCol="words", outputCol="filtered_words")
filtered_data = remover.transform(words_df)

print("\nAfter Stopword Removal:")
filtered_data.select("file_name", "filtered_words").show(5, truncate=False)



#  TF-IDF Calculation


# Term Frequency
hashingTF = HashingTF(
    inputCol="filtered_words",
    outputCol="raw_features",
    numFeatures=1000
)

featurized_data = hashingTF.transform(filtered_data)

# Inverse Document Frequency
idf = IDF(inputCol="raw_features", outputCol="tfidf_features")
idf_model = idf.fit(featurized_data)
tfidf_data = idf_model.transform(featurized_data)

print("\nTF-IDF Features Created:")
tfidf_data.select("file_name", "tfidf_features").show(5, truncate=False)



#  Normalize Feature Vectors


normalizer = Normalizer(
    inputCol="tfidf_features",
    outputCol="norm_features"
)

normalized_data = normalizer.transform(tfidf_data)

unique_books = normalized_data.select(
    "file_name", "norm_features"
).distinct()

print("\nNormalized Feature Vectors:")
unique_books.show(5, truncate=False)



#  Cosine Similarity Calculation


def cosine_similarity(v1, v2):
    arr1 = v1.toArray()
    arr2 = v2.toArray()

    norm1 = np.linalg.norm(arr1)
    norm2 = np.linalg.norm(arr2)

    if norm1 == 0 or norm2 == 0:
        return 0.0

    return float(np.dot(arr1, arr2) / (norm1 * norm2))


cosine_udf = udf(cosine_similarity, DoubleType())

df1 = unique_books.alias("a")
df2 = unique_books.alias("b")

similarity_df = df1.join(
    df2,
    col("a.file_name") < col("b.file_name")
).withColumn(
    "cosine_similarity",
    cosine_udf(col("a.norm_features"), col("b.norm_features"))
)

print("\nTop 5 Similar Book Pairs:")
similarity_df.select(
    col("a.file_name").alias("book_1"),
    col("b.file_name").alias("book_2"),
    col("cosine_similarity")
).orderBy(col("cosine_similarity").desc()).show(5, truncate=False)


spark.stop()
