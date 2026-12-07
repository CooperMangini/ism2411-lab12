import csv
from datetime import datetime
print("--- Exercise 1 ---")
with open("data/sales.csv", newline="") as f:
    print("sales.csv opened successfully")
    print("\n--- Exercise 2 ---")
with open("data/sales.csv", newline="") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
        print("\n--- Exercise 3 ---")
with open("data/sales.csv", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    print("Header:", header)
    for row in reader:
        print(row)
        print("\n--- Exercise 4 ---")
total_revenue = 0
with open("data/sales.csv", newline="") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        product = row[0]
        price = float(row[1])
        qty = int(row[2])
        total = price * qty
        total_revenue += total
        print(f"{product}: {qty} units × ${price:.2f} = ${total:,.2f}")
print(f"Total revenue: ${total_revenue:,.2f}")
print("\n--- Exercise 5 ---")
rows_read = 0
rows_written = 0
with open("data/sales.csv", newline="") as infile, \
     open("data/cleaned.csv", "w", newline="") as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)
    next(reader)
    writer.writerow(["Product", "Price", "Qty", "Total"])
    for row in reader:
        rows_read += 1
        price = float(row[1])
        qty = int(row[2])
        total = price * qty
        if total > 100:
            writer.writerow([row[0], price, qty, round(total, 2)])
            rows_written += 1
print(f"Wrote {rows_written} of {rows_read} rows to data/cleaned.csv")
print("\n--- Exercise 6 ---")
# csv.reader gives plain lists, so you access values by position (row[1]).
# It's fast and simple, but breaks if columns get reordered.
# DictReader accesses values by column name (row["price"]), which is more readable
# and safer when columns change or there are many columns.
dict_total = 0
with open("data/sales.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        price = float(row["price"])
        qty = int(row["quantity"])
        total = price * qty
        dict_total += total
        print(f"{row['product']}: {qty} units × ${price:.2f} = ${total:,.2f}")
print(f"Total revenue: ${dict_total:,.2f}")
print("\n--- Exercise 7 ---")
summary = {}
with open("data/sales.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        revenue = float(row["price"]) * int(row["quantity"])
        name = row["product"]
        summary[name] = summary.get(name, 0) + revenue
for name in sorted(summary):
    print(f"{name}: ${summary[name]:,.2f}")
    print("\n--- Exercise 8 ---")
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
with open("data/run_log.txt", "a") as log:
    log.write(f"{timestamp} - Total revenue: ${total_revenue:,.2f}\n")
print("Log entry added to data/run_log.txt")
