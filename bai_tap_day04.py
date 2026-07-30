# Dataset raw_registers & orders:
raw_registers = [
    {"name": "  Nguyen Van An  ", "email": "an.nguyen@gmail.com", "phone": "0987654321"},
    {"name": "Tran Thi Bich", "email": "bich_gmail.com", "phone": "0912345678"},
    {"name": "Le Hoang Cuong", "email": "cuong@rikkei.edu.vn", "phone": "0123456789"},
    {"name": "  Pham Minh Dung ", "email": "dung@gmail.com  ", "phone": "0355667788"}
]

orders = [
    {"id": "DH01", "total": "12500000", "discount_code": "VIP10", "is_vip": True},
    {"id": "DH02", "total": "450000", "discount_code": "INVALID", "is_vip": False},
    {"id": "DH03", "total": "ABC_ERROR", "discount_code": "", "is_vip": False},
    {"id": "DH04", "total": "8500000", "discount_code": "VIP20", "is_vip": True}
]


# Bài 1
def validate_registration_input(name, email, phone):
    clean_name = name.strip()
    clean_email = email.strip().lower()
    clean_phone = phone.strip()

    valid_prefixes = ("03", "05", "07", "08", "09")
    if "@" not in clean_email:
        status = "Trạng thái: KHÔNG HỢP LỆ (Thiếu '@')"
    elif len(clean_phone) !=10:
        status = "Trạng thái: KHÔNG HỢP LỆ (Độ dài SDT phải là 10 số)"
    elif not clean_phone.isdigit():
        status = "Trạng thái: KHÔNG HỢP LỆ (SDT phải là dãy số)"
    elif not clean_phone.startswith(valid_prefixes):
        status = "Trạng thái: KHÔNG HỢP LỆ (Sai đầu số VN)"
    else:
        status = "Trạng thái: HỢP LỆ"

    return clean_name, clean_email, clean_phone, status

print("\nBÁO CÁO CHUẨN HÓA & VALIDATE THÔNG TIN ĐĂNG KÝ")
for index, register in enumerate(raw_registers):
    name, email, phone, status = validate_registration_input(register['name'], register['email'], register['phone'])
    print(f"[{index+1}] {name} | Email: {email} | SDT: {phone} -> {status}")


# Bài 2
def safe_process_invoice(order_id, raw_total, discount_code, is_vip):
    try:
        subtotal = float(raw_total)
        discount_rate = 0.0
        if is_vip and discount_code == "VIP10":
            discount_rate = 0.1
        elif is_vip and discount_code == "VIP20":
            discount_rate = 0.2

        discount = subtotal * discount_rate
        subtotal_after_discount = subtotal - discount
        vat = subtotal_after_discount * 0.1
        final_total = subtotal_after_discount + vat

        status = "HÓA ĐƠN LỚN (VIP)" if final_total > 10000000 else "HÓA ĐƠN THƯỜNG"
        return order_id, subtotal, final_total, discount, vat, status
    except ValueError:
        print(f"Xử lý lỗi [{order_id}]: Số tiền '{raw_total}' không hợp lệ! Bỏ qua đơn hàng.")
        return None

print("\nBÁO CÁO XỬ LÝ HÓA ĐƠN AN TOÀN (TRY-EXCEPT & VAT)")
for order in orders:
    result = safe_process_invoice(order['id'], order['total'], order['discount_code'], order['is_vip'])
    if not result:
        continue
    order_id, subtotal, final_total, discount, vat, status = result
    if discount > 0:
        print(f"[{order_id}] Tiền hàng: {subtotal:,.0f} | CK ({order['discount_code']}): {discount:,.0f} | VAT 10%: {vat:,.0f} -> Tổng: {final_total:,.0f} VNĐ [{status}]")
    else:
        print(f"[{order_id}] Tiền hàng: {subtotal:,.0f} | CK: {discount:,.0f} | VAT 10%: {vat:,.0f} -> Tổng: {final_total:,.0f} VNĐ [{status}]")