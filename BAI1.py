raw_logs = []
processed_logs = []


def clean_logs():
    """Nhập và làm sạch dữ liệu log"""
    global raw_logs

    text = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")

    table = str.maketrans("", "", "!@#$")
    text = text.translate(table)

    raw_logs = [log.strip() for log in text.split(";") if log.strip()]

    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")


def filter_logs():
    """Lọc log ERROR hoặc CRITICAL"""
    global processed_logs

    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    processed_logs = [
        log
        for log in raw_logs
        if "ERROR" in log.upper() or "CRITICAL" in log.upper()
    ]

    print("\n--- LỌC CẢNH BÁO ---")

    if not processed_logs:
        print("Không tìm thấy cảnh báo nguy hiểm.")
    else:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
        for log in processed_logs:
            print("-", log)


def mask_ip():
    """Mã hóa địa chỉ IP"""
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    if not processed_logs:
        print("Chưa có log nguy hiểm để mã hóa.")
        return

    print("\n--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:")

    result = []

    for log in processed_logs:
        words = log.split()

        for i in range(len(words)):
            if "." in words[i]:
                parts = words[i].split(".")
                if len(parts) == 4:
                    parts[2] = "*"
                    parts[3] = "*"
                    words[i] = ".".join(parts)

        result.append(" ".join(words))

    for i, log in enumerate(result, 1):
        print(f"{i}. {log}")


def main():
    """Chương trình chính"""

    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            print("\n--- NẠP DỮ LIỆU LOG ---")
            clean_logs()

        elif choice == "2":
            filter_logs()

        elif choice == "3":
            mask_ip()

        elif choice == "4":
            print("Đóng hệ thống...")
            break

        else:
            print("Lựa chọn không hợp lệ!")

main()