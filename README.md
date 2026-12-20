# Banking Data Pipeline using AWS

An automated, event-driven ETL pipeline that processes banking transaction data using AWS services and Python.

## Project Overview

This project demonstrates how to build a serverless data pipeline that automatically ingests banking transaction CSV files, performs data cleaning and transformation, stores processed data in Amazon S3, and enables SQL-based analytics using Amazon Athena.

## Architecture

![Banking Data Pipeline Architecture](architecture/banking_pipeline_architecture.png)

**Pipeline Flow:**

Banking CSV → Amazon S3 (Raw) → AWS Lambda (Python ETL) → Amazon S3 (Processed) → AWS Glue Crawler → Glue Data Catalog → Amazon Athena.

CloudWatch handles monitoring, while IAM manages permissions.

## Technologies Used

| Technology | Purpose |
|---|---|
| Amazon S3 | Raw and processed data storage |
| AWS Lambda | Automated ETL execution |
| Python | Data cleaning and transformation |
| AWS Glue Crawler | Schema discovery |
| AWS Glue Data Catalog | Metadata management |
| Amazon Athena | SQL-based analytics |
| Amazon CloudWatch | Execution logs and monitoring |
| AWS IAM | Access management |

## Project Workflow

### 1. Data Ingestion
- Uploaded banking transaction CSV files to the S3 `raw-data/` folder.
- Configured an S3 ObjectCreated event to trigger AWS Lambda for CSV uploads.

### 2. Data Transformation
AWS Lambda executes Python ETL logic to:
- Read transaction data from Amazon S3.
- Standardize transaction types and statuses.
- Convert transaction dates into a consistent format.
- Extract transaction month and year.
- Remove transactions with non-positive amounts.

### 3. Data Storage
- Generated the transformed CSV file.
- Stored the output in the S3 `processed-data/` folder.

### 4. Metadata Management
- Configured an AWS Glue Crawler to scan processed data.
- Created the `banking_db` database.
- Registered the `processed_data` table in the Glue Data Catalog.
- The crawler is currently configured for on-demand execution.

### 5. Data Analysis
Used Amazon Athena to execute SQL queries on processed banking transactions.

Example:

```sql
SELECT city,
       COUNT(*) AS total_transactions,
       ROUND(SUM(amount), 2) AS total_amount
FROM processed_data
GROUP BY city
ORDER BY total_amount DESC;
```

Other analyses include:
- Transaction status distribution.
- Payment method analysis.
- Monthly transaction trends.
- Total transaction amount.

## Validation Results

- Successfully processed 1,000 banking transaction records.
- Verified automated S3-to-Lambda execution.
- Confirmed processed CSV output in Amazon S3.
- Successfully queried the Glue Data Catalog table using Athena.
- Verified Lambda execution through CloudWatch logs.

## AWS Configuration

| Resource | Configuration |
|---|---|
| S3 Bucket | `nainesh-banking-pipeline-2026` |
| Lambda Function | `banking_etl_function` |
| Glue Database | `banking_db` |
| Glue Table | `processed_data` |
| AWS Region | `ap-south-1` (Mumbai) |

## Project Structure

```text
banking-data-pipeline-aws/
│
├── data/
│   ├── banking_transactions_raw.csv
│   └── banking_transactions_processed.csv
│
├── scripts/
│   ├── inspect_data.py
│   └── etl_process.py
│
├── architecture/
│   └── banking_pipeline_architecture.png
│
├── screenshots/
│
└── README.md
```

## Key Learnings

- Built an event-driven ETL pipeline using AWS.
- Implemented serverless data processing with Lambda.
- Worked with Amazon S3, AWS Glue and Athena.
- Performed SQL-based data analysis.
- Configured IAM permissions and CloudWatch monitoring.

## Future Enhancements

- Add SNS email notifications.
- Implement data quality validation.
- Introduce automated Glue Crawler execution.
- Explore data partitioning and query optimization.
- Connect processed data to Power BI for visualization.

