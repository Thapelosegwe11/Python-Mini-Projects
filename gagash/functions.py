# Invoice algorithm challenge

def generate_invoice(date, amount, customer):
    print("==" * 10)
    print("\t INVOICE\t")
    print("==" * 10)
    print(f"Dear {customer} your bill is : R{amount: .2f} amount due on {date}")

generate_invoice(customer="Thapelo Segwe", amount= 357.99, date="02/01/2026")


