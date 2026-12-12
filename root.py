def tax_on(income):
    if income<300000:
        return 0
    else:
        return 0.3*income

print(tax_on(200000))
print(tax_on(500000))
print(tax_on(300000))