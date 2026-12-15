class Invoice:
    def __init__(self,invoice_no, customer, date, items, subtotal, cgst, sgst, igst, total):
        self.invoice_no = invoice_no
        self.customer = customer
        self.date = date
        self.items = items
        self.subtotal = subtotal
        self.cgst = cgst
        self.sgst = sgst
        self.igst = igst
        self.total = total

    def __str__(self):
        return f'{self.invoice_no} | Rs {self.total:.2f}'