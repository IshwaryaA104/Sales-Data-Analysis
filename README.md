# Week 2 — Sales Data Analysis Using Python

## Project Overview
This project analyzes a sample sales dataset using Python, Pandas, and Matplotlib. It combines multiple CSV files, handles missing values, calculates sales revenue, identifies monthly trends and top-selling products, and compares sales across cities.

## Key Objectives
- Import and combine multiple CSV files using Pandas.
- Clean missing and invalid values.
- Analyze monthly sales trends.
- Identify top-selling products.
- Compare sales by city.
- Create charts using Matplotlib.

## Tools and Libraries
- Python 3.8+
- Pandas
- NumPy
- Matplotlib
- VS Code or Google Colab

## Project Structure
```text
Sales-Data-Analysis/
├── main.py
├── README.md
├── requirements.txt
├── data/
│   ├── sales_data_part1.csv
│   └── sales_data_part2.csv
├── outputs/
│   └── (generated charts and cleaned CSV appear here)
└── screenshots/
    └── (add your terminal screenshot here)
```

## Setup and Run
1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Run the program:

```bash
python main.py
```

## Data Cleaning
- Combines all `.csv` files inside the `data` folder.
- Converts the Date column to a valid date format and removes rows with invalid dates.
- Replaces missing Product and City values with `Unknown`.
- Converts Quantity and UnitPrice to numeric values and fills missing values using the column median.
- Calculates `Sales` as Quantity × UnitPrice.

## Analysis and Deliverables
The program displays:
- Total number of orders
- Total and average sales
- Monthly sales
- Top five products by sales
- Sales by city

It also generates these files inside `outputs/`:
- `cleaned_sales_data.csv`
- `monthly_sales.png`
- `top_products.png`
- `city_sales.png`

## Dataset Note
The included CSV files are sample learning data created for this project. They contain six months of example orders and a few missing values so the data-cleaning steps can be demonstrated. They are not actual company sales records.

## Author
Add your name here before publishing.
