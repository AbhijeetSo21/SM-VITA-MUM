// Databricks notebook source
val book = sc.textFile("/FileStore/tables/book.txt")

// COMMAND ----------

book.collect

// COMMAND ----------

book.flatMap(i => i.split(" ")).map(i => (i,1)).reduceByKey((x,y) => (x+y)).collect


// COMMAND ----------


