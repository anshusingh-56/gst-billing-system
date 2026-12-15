class Product:
    def __init__(self,name,hsn_code,price,gst_rate,stock):
        self.name = name
        self.hsn_code = hsn_code
        self.price = price
        self.gst_rate = gst_rate
        self.stock = stock

    def price_with_gst(self):
        return self.price + self.price * self.gst_rate / 100

    def __str__(self):
        return f"{self.name} | {self.price} | {self.gst_rate} | {self.stock}"