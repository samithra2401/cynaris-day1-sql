
# Data Cleaning Log
## Project: Titanic Dataset

### 1. Dataset Information
- Original Rows: 891
- Original Columns: 12

### 2. Duplicate Removal
- Duplicate rows identified: 0
- Duplicate rows removed: 0

### 3. Missing Value Handling
- Age: Filled using Median
- Cabin: Filled using Unknown
- Embarked: Filled using Mode

### 4. Data Standardization
- Column names converted to lowercase.
- Whitespace removed from column names.
- Data types verified and standardized.

### 5. Outlier Handling
- Method: IQR (Interquartile Range)
- Age outliers: 66
- Fare outliers: 116
- Outliers handled using capping.

### 6. Final Data Quality
- Final Rows: 891
- Final Columns: 12
- Missing Values: 0
- Duplicate Rows: 0

### 7. Output
- clean_data.csv
