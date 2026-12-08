"""Monthly customer report for the sales team."""
import csv


def total_spend_per_customer(customers, orders):
    totals = {}
    for customer in customers:
        totals[customer["id"]] = 0
        for order in orders:
            if order["customer_id"] == customer["id"]:
                totals[customer["id"]] += order["amount"]
    return totals


def region_for_each_order(db):
    regions = []
    for (customer_id,) in db.execute("SELECT customer_id FROM orders").fetchall():
        row = db.execute("SELECT region FROM customers WHERE id = ?", (customer_id,)).fetchone()
        regions.append(row[0])
    return regions


def average_cost(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    costs = [float(r["cost"]) for r in rows]
    return sum(costs) / len(costs)
