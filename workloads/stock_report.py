"""Stock level report. Written carefully: this file is the clean test case."""
import csv


def stock_by_warehouse(items):
    totals = {}
    for item in items:
        totals[item["warehouse"]] = totals.get(item["warehouse"], 0) + item["quantity"]
    return totals


def low_stock(items, limit=10):
    return [item["sku"] for item in items if item["quantity"] < limit]


def total_value(path):
    total = 0.0
    with open(path, newline="") as f:
        reader = csv.reader(f)
        header = next(reader)
        i_qty, i_price = header.index("quantity"), header.index("price")
        for row in reader:
            total += float(row[i_qty]) * float(row[i_price])
    return round(total, 2)
