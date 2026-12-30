# DynamoDB Food Database Assignment

This project loads food data from `generic-food.csv` into an AWS DynamoDB table.

## Files

- `populate_food_database.py` - Reads the CSV file and inserts records into DynamoDB.
- `generic-food.csv` - Source data containing food names, scientific names, groups, and sub-groups.

## Prerequisites

- Python 3
- AWS account
- AWS credentials configured locally
- `boto3` installed
- A DynamoDB table named `FoodDatabase`

Install the AWS SDK for Python:

```bash
pip install boto3
```

## Usage

1. Create the `FoodDatabase` table in the `ap-south-1` region.
2. Configure the table primary key to match the key used by the assignment.
3. Make sure `populate_food_database.py` and `generic-food.csv` are in the same directory.
4. Run the script:

```bash
python populate_food_database.py
```

The script reads each CSV row and skips entries without a scientific name.
