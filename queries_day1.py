
import sqlite3
import pandas as pd

conn = sqlite3.connect(':memory:')

conn.execute("""
CREATE TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    region TEXT,
    amount REAL,
    sale_date TEXT,
    quantity INTEGER,
    discount REAL
)
""")

data = [
    (1,'Laptop','North',85000,'2026-01-15',2,0.05),
    (2,'Phone','South',45000,'2026-02-20',5,0.10),
    (3,'Tablet','East',32000,'2026-01-28',3,0.00),
    (4,'Laptop','West',85000,'2026-03-10',1,0.15),
    (5,'Phone','North',45000,'2026-02-05',4,0.05),
    (6,'Headphones','South',8000,'2026-03-15',10,0.00),
    (7,'Tablet','North',32000,'2026-04-01',2,0.08),
    (8,'Laptop','East',85000,'2026-01-20',3,0.10),
    (9,'Phone','West',45000,'2026-04-18',6,0.00),
    (10,'Headphones','East',8000,'2026-02-28',8,0.05),
    (11,'Tablet','South',32000,'2026-03-22',1,0.12),
    (12,'Laptop','South',85000,'2026-05-10',2,None)
]

conn.executemany(
    "INSERT INTO sales VALUES (?, ?, ?, ?, ?, ?, ?)", data
)
conn.commit()

queries = {
    "1. All sales": "SELECT * FROM sales",
    "2. Product names": "SELECT product FROM sales",
    "3. Amount above 40000": "SELECT * FROM sales WHERE amount > 40000",
    "4. South region": "SELECT * FROM sales WHERE region = 'South'",
    "5. Laptop sales": "SELECT * FROM sales WHERE product = 'Laptop'",
    "6. AND condition": "SELECT * FROM sales WHERE region = 'South' AND amount > 30000",
    "7. OR condition": "SELECT * FROM sales WHERE region = 'North' OR region = 'East'",
    "8. NOT condition": "SELECT * FROM sales WHERE NOT region = 'South'",
    "9. LIKE condition": "SELECT * FROM sales WHERE product LIKE 'L%'",
    "10. IN condition": "SELECT * FROM sales WHERE region IN ('North', 'West')",
}

for title, sql in queries.items():
    print("\n", title)
    print(pd.read_sql(sql, conn))

print("\nBETWEEN condition")
print(pd.read_sql(
    "SELECT * FROM sales WHERE amount BETWEEN 30000 AND 50000", conn
))

print("\nIS NULL condition")
print(pd.read_sql(
    "SELECT * FROM sales WHERE discount IS NULL", conn
))

df = pd.read_sql("SELECT * FROM sales", conn)
df.to_csv("sales_output.csv", index=False)

print("\nDay 1 SQL task completed!")
