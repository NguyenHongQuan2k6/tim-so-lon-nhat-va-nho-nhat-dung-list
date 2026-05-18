# Bài 4: Tìm số lớn nhất và nhỏ nhất
# Viết chương trình cho người dùng nhập các số (kết thúc bằng 'done'), sau đó in:

# Số lớn nhất.

# Số nhỏ nhất.
số_lưu_trong_danh_sách = []
while True:
    dòng = input("Nhập số vào đây (ấn \"done\" để hoàn thành): ")
    if dòng == "done":
        break
    try:
        số = int(dòng)
    except:
        print("Hãy nhập lại đã xảy ra lỗi")
        continue

    số_lưu_trong_danh_sách.append(số)
if len(số_lưu_trong_danh_sách) > 0:
    số_lớn_nhất = max(số_lưu_trong_danh_sách)
    số_nhỏ_nhất = min(số_lưu_trong_danh_sách)
    print(f"số lớn nhất trong danh sách là: {số_lớn_nhất}, số nhỏ nhất trong danh sách là: {số_nhỏ_nhất}")
else:
    print("Bạn chưa nhập số hay kí tự nào")