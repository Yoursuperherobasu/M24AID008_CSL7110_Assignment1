from pyspark.sql import SparkSession
from pyspark.sql.functions import input_file_name, regexp_extract, col, count



#  Create Spark Session

spark = SparkSession.builder \
    .appName("Author_Influence_Network") \
    .getOrCreate()



# Load Dataset

books_df = spark.read.text(
    "file:///Users/basusingh/Desktop/CSL7110_Assignment1/D184MB/*.txt"
).withColumn("file_name", input_file_name())

print("\nLoaded Data:")
books_df.show(5, truncate=False)



# Extract Author Metadata


authors_df = books_df.filter(
    col("value").contains("Author:")
).withColumn(
    "author",
    regexp_extract(col("value"), r"Author:\s*(.*)", 1)
)

print("\nExtracted Authors:")
authors_df.select("file_name", "author").show(5, truncate=False)



# Extract Release Year


release_df = books_df.filter(
    col("value").contains("Release Date:")
).withColumn(
    "release_year",
    regexp_extract(col("value"), r"(\d{4})", 1)
)

print("\nExtracted Release Years:")
release_df.select("file_name", "release_year").show(5, truncate=False)



# Join Metadata


books_meta = authors_df.select("file_name", "author") \
    .join(
        release_df.select("file_name", "release_year"),
        on="file_name",
        how="inner"
    )

print("\nCombined Metadata:")
books_meta.show(10, truncate=False)


# Clean Metadata


books_meta_clean = books_meta \
    .filter((col("author") != "") & (col("release_year") != "")) \
    .withColumn("release_year", col("release_year").cast("int"))

print("\nCleaned Metadata:")
books_meta_clean.show(10, truncate=False)



#  Create Influence Edges (5-Year Window)


X = 5  # time window

edges_df = books_meta_clean.alias("a").join(
    books_meta_clean.alias("b"),
    (col("a.author") != col("b.author")) &
    (col("b.release_year") >= col("a.release_year")) &
    (col("b.release_year") <= col("a.release_year") + X)
).select(
    col("a.author").alias("author1"),
    col("b.author").alias("author2")
).distinct()

print("\nInfluence Edges (author1 -> author2):")
edges_df.show(20, truncate=False)



# Calculate Out-Degree


out_degree = edges_df.groupBy("author1") \
    .agg(count("*").alias("out_degree")) \
    .orderBy(col("out_degree").desc())

print("\nTop Authors by Out-Degree:")
out_degree.show(5, truncate=False)



# Calculate In-Degree


in_degree = edges_df.groupBy("author2") \
    .agg(count("*").alias("in_degree")) \
    .orderBy(col("in_degree").desc())

print("\nTop Authors by In-Degree:")
in_degree.show(5, truncate=False)


spark.stop()
