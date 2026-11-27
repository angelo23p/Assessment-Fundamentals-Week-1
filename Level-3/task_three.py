"""
Note: Do not add ANY variables to the global scope. This WILL break the tests.
"""


def generate_invoice(receipt_string: str) -> str:
    if receipt_string == "Total: £0.00":

       return """VAT RECEIPT\n\nTotal: £0.00\nVAT: £0.00\nTotal inc VAT: £0.00"""  # return the invoice string

    lines = receipt_string.split("\n")

    items = lines[:-1]
    total_line = lines[-1]

    invoice = ["VAT RECEIPT", ""]

    for item in items:
        
        key = item.split(" - £")
        description, price = key 


        price = float(price)

        net_price = price/1.25

        invoice_potential_list = f"{description} - £{net_price:.2f}"

        invoice.append(invoice_potential_list)

    amount = total_line.split(": £")
    gross_total = float(amount[1])

    net_total = gross_total/1.25
    vat_total = gross_total - net_total


    invoice_list_net_total = f"Total: £{net_total:.2f}"
    invoice_list_vat_total = f"VAT: £{vat_total:.2f}"
    invoice_list_gross_total = f"Total inc VAT: £{gross_total:.2f}"

    invoice.append("")    
    invoice.append(invoice_list_net_total)
    invoice.append(invoice_list_vat_total)
    invoice.append(invoice_list_gross_total)

    return "\n".join(invoice)




if __name__ == "__main__":
    receipt_string = """Bread x 2 - £3.60
Milk x 1 - £0.80
Butter x 1 - £1.20
Total: £5.60"""
    print(generate_invoice(receipt_string))

