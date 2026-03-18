import matplotlib.pyplot as plt

# Loan parameters
amount = 11413
periods = 60
int_rate = 0.26 / 12  # monthly interest rate

# Calculate monthly payment
a = int_rate * (1 + int_rate) ** periods
b = (1 + int_rate) ** periods - 1
payment = amount * (a / b)

print(f'Monthly payment: {payment:.2f}\n')

# Initialize balance
balance = amount

# Print table header
print(f"{'Period':>6} {'Payment':>10} {'Principal':>12} {'Interest':>10} {'Balance':>12}")
print("-" * 60)

# Generate amortization table
data_periods=[]
data_int=[]
data_principal=[]
for period in range(1, periods + 1):
    interest = balance * int_rate
    principal = payment - interest
    balance -= principal
    data_periods.append(period)
    data_int.append(interest)
    data_principal.append(principal)

    print(f"{period:>6} {payment:>10.2f} {principal:>12.2f} {interest:>10.2f} {balance:>12.2f}")
    

fig , ax1 = plt.subplots()
ax1.plot(data_periods, data_int, 'r-', label="interest",marker='.') # 'r-' makes it a red line

ax1.plot(data_periods, data_principal, 'g--',label="Principal payment",) # 'g--' makes it a green dashed line

ax1.set_title("Car Loan Graphic")
ax1.set_xlabel("Months")
ax1.set_ylabel("Portion towards principal/interest")
plt.legend()
plt.show()