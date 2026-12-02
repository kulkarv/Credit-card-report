THRESHOLD = 0.30
MIN_CHECKING = 2000
checking_balance = 5000

cards = [
    {"name": "Card A", "balance": 2400, "limit": 5000},
    {"name": "Card B", "balance": 900,  "limit": 6000},
    {"name": "Card C", "balance": 3500, "limit": 7000},
]

available = checking_balance - MIN_CHECKING
print(f"Checking: ${checking_balance:,.0f} | Floor: ${MIN_CHECKING:,.0f} | "
      f"Available to pay: ${max(available, 0):,.0f}\n")

for c in cards:
    util = c["balance"] / c["limit"]
    status = f"{c['name']}: ${c['balance']:,.0f} / ${c['limit']:,.0f} = {util:.0%}"
    if util <= THRESHOLD:
        print(status, "-> OK, no payment needed")
        continue
    needed = c["balance"] - THRESHOLD * c["limit"]
    pay = min(needed, max(available, 0))
    available -= pay
    if pay <= 0:
        print(status, "-> Over 30% but no spare cash above your floor")
    elif pay < needed:
        print(status, f"-> RECOMMEND paying ${pay:,.0f} (partial; ${needed:,.0f} needed)")
    else:
        print(status, f"-> RECOMMEND paying ${pay:,.0f}")
