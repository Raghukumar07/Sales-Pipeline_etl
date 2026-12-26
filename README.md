# Sales-Pipeline_etl
# Sales Data Pipeline

Flow: sales.csv -> pandas cleaning -> SQLite star schema -> SQL reports.

## Run
    pip install -r requirements.txt
    python etl.py

## Cleaning rules
- Remove repeated order IDs
- Skip orders with no quantity or price
- Fix extra spaces and capital letters in names and cities

## Model
fact_sales joins to dim_customer and dim_product. The data is made-up sample data.
