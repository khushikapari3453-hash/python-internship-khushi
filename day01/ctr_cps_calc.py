clicks=int(input("enter total clicks:"))
empression=int(input("enter total empression:"))
spent=float(input("enter total spent:"))
leads=int(input("enter leads:"))

if empression>0 and clicks>0 and leads>0:
    ctr=(clicks/empression)*100
    cps=spent/clicks
    cpl=spent/leads

    print(f"CTR is:{ctr:.2f}%")
    print(f"CPS is:₹{cps:.2f}")
    print(f"CPL is:₹{cpl:.2f}")

    print(f"summary:CTR is{ctr:.2f}%,CPS is:₹{cps:.2f},CPL is:₹{cpl:.2f}")

else:
    print("clicks,leads and empression must be zero.")