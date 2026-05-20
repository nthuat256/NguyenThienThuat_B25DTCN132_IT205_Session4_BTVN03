so_luong_hoa_don = int(input("Nhập số lượng hóa đơn trong ca: "))

hoa_don_cao_nhat = None
hoa_don_thap_nhat = None

for i in range(1, so_luong_hoa_don + 1):
    gia_tri_hoa_don = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))

    if hoa_don_cao_nhat is None or gia_tri_hoa_don > hoa_don_cao_nhat:
        hoa_don_cao_nhat = gia_tri_hoa_don
        
    if hoa_don_thap_nhat is None or gia_tri_hoa_don < hoa_don_thap_nhat:
        hoa_don_thap_nhat = gia_tri_hoa_don

print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {hoa_don_cao_nhat} VND")
print(f"Hóa đơn có giá trị thấp nhất: {hoa_don_thap_nhat} VND")