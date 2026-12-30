import boto3
import csv

#Connect to DynamoDB
dynamodb=boto3.resource(
    "dynamodb",
    region_name="ap-south-1"
)
table=dynamodb.Table("FoodDatabase")
# Read the CSV file
with open("generic-food.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    with table.batch_writer() as batch:
        for row in reader:
            scientific_name = row["SCIENTIFIC NAME"].strip()

            if not scientific_name or scientific_name.upper() == "NULL":
                continue
            item = {
                "food_name": row["FOOD NAME"].strip(),
                "scientific_name": scientific_name,
                "group": row["GROUP"].strip(),
                "sub_group": row["SUB GROUP"].strip()
            }

            batch.put_item(Item=item)

print("Food records inserted successfully!")