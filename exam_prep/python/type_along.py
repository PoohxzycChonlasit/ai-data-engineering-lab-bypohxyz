"""พิมพ์ตาม แล้วแก้ amount ใน input เพื่อทำนายยอดใหม่ก่อนรัน."""
rows = [
    {"customer": "Nok", "quantity": "2", "price": "15"},
    {"customer": "Nok", "quantity": "1", "price": "10"},
    {"customer": "Mali", "quantity": "3", "price": "5"},
]
total_by_customer = {}
for row in rows:
    customer = row["customer"]
    amount = int(row["quantity"]) * int(row["price"])
    total_by_customer[customer] = total_by_customer.get(customer, 0) + amount
print(total_by_customer)  # {'Nok': 40, 'Mali': 15}
