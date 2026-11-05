#Problem 9 : Electricity Bill with Progressive Tiers
def electricity_bill(kwh):
    if kwh < 0:
        return None
    tier1_kwh = min(kwh, 50)
    tier2_kwh = min(max(kwh - 50, 0), 150)
    tier3_kwh = max(kwh - 200, 0)

    energy_charge = (tier1_kwh * 480) + (tier2_kwh * 610) + (tier3_kwh * 730)
    total_bill = (energy_charge + 2000) * 1.10
    return round(total_bill)

print()
for kwh in [0, 35, 50, 120, 200, 350]:
    bill_riel = electricity_bill(kwh)
    bill_usd = bill_riel / 4100
    print(f"{kwh:5} kwh -> {bill_riel:10,} riel (= {bill_usd:7.2f} USD)")

print("---Monthly Electricity Bill---")
user_kwh = float(input("Enter your monthly consumption in kwh: "))
user_bill = electricity_bill(user_kwh)
if user_bill is not None:
    print(f"Your total bill is: {user_bill:,} riel (= {user_bill / 4100:.2f} USD)")
