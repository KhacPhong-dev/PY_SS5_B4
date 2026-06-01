branch_count = int(input("Nhập số chi nhánh: "))

for b in range(1, branch_count + 1):
    print(f"\nChi nhánh {b}")

    for c in range(1, 3):
        while True:
            students = int(input(f"Nhập số học viên lớp {c}: "))

            if students < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue
            break

        if students == 0:
            print(f"Chi nhánh {b} - Lớp {c}: Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue

        if students >= 20:
            status = "Lớp học ổn định"
        else:
            status = "Lớp cần được nhắc nhở theo dõi"

        print(f"Chi nhánh {b} - Lớp {c}: {status}")


# nhập số chi nhánh
# lặp chi nhánh:
#     lặp 2 lớp:
#         nhập sĩ số
#         nếu <0: nhập lại
#         nếu =0: báo bỏ qua
#         nếu >=20: ổn định
#         else: cần theo dõi