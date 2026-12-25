# E-Commerce Data Engineering Project

## Project Overview
An end-to-end data engineering project that processes
e-commerce data using Python, MySQL and AWS.

## Technologies Used
- Python
- Pandas and NumPy
- MySQL
- AWS S3
- AWS Athena
- AWS Glue
- Git and GitHub

## Project Architecture

MySQL → Python ETL → Data Validation → Data Cleaning
→ Data Analytics → AWS S3 → AWS Athena

## Project Structure

- extract.py: Extracts data from MySQL
- validate.py: Validates source data
- clean.py: Cleans and transforms data
- analytics.py: Generates business KPIs
- upload_to_s3.py: Uploads datasets to AWS S3
- data/raw/: Raw CSV files
- data/cleaned/: Cleaned CSV files
- data/curated/: Analytics outputs

## Business Insights
- Total Revenue: 172,000
- Total Orders: 7
- Total Units Sold: 13
- Gross Profit: 38,600
- Average Order Value: 24,571.43

## AWS Components
- Amazon S3 for data storage
- Amazon Athena for SQL querying
- Amazon Glue catalog and Crawlers