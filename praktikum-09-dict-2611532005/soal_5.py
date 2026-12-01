n = int(input("Number of deposits: "))
totals = {}

for i in range(n):
    name, amount = input().split()
    amount = int(amount)
    if name in totals:
        totals[name] = totals[name] + amount
    else:
        totals[name] = amount

total_cash = 0
first_name = ""
top_total = 0

for name, total in totals.items():
    print(f"{name}: {total}")
    total_cash = total_cash + total
    if total > top_total:
        first_name = name
        top_total = total
print("Total cash:", total_cash)
print(f"Top contributor: {first_name} ({top_total})")