import urllib.request

TOPIC = "rishi-cards-7f3k9x2"   # <- change to your topic name

THRESHOLD = 0.30
MIN_CHECKING = 2000
checking_balance = 5000

cards = [
    {"name": "Card A", "balance": 2400, "limit": 5000},
    {"name": "Card B", "balance": 900,  "limit": 6000},
    {"name": "Card C", "balance": 3500, "limit": 7000},
]

available = checking_balance - MIN_CHECKING
lines = []

for c in cards:
    util = c["balance"] / c["limit"]
    status = f"{c['name']}: {util:.0%} used"
    if util <= THRESHOLD:
        lines.append(f"{status} - OK")
        continue
    needed = c["balance"] - THRESHOLD * c["limit"]
    pay = min(needed, max(available, 0))
    available -= pay
    if pay <= 0:
        lines.append(f"{status} - over 30%, no spare cash above floor")
    elif pay < needed:
        lines.append(f"{status} - PAY ${pay:,.0f} (partial, ${needed:,.0f} needed)")
    else:
        lines.append(f"{status} - PAY ${pay:,.0f}")

message = "\n".join(lines)
print(message)

req = urllib.request.Request(
    f"https://ntfy.sh/{TOPIC}",
    data=message.encode("utf-8"),
    headers={"Title": "Card check"},
)
urllib.request.urlopen(req)
print("Notification sent")
