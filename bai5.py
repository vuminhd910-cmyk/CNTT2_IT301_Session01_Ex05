import time

def loyal_customers(buyers, min_orders):
    normalized = []

    for buyer in buyers:
        normalized.append(buyer.strip().upper())

    result = []

    for buyer in normalized:
        if normalized.count(buyer) >= min_orders:
            if buyer not in result:
                result.append(buyer)

    result.sort()

    return result

def loyal_customers_fast(buyers, min_orders):
    normalized = []

    for buyer in buyers:
        normalized.append(buyer.strip().upper())

    normalized.sort()

    result = []
    i = 0
    n = len(normalized)

    while i < n:
        j = i + 1

        while j < n and normalized[j] == normalized[i]:
            j += 1

        if j - i >= min_orders:
            result.append(normalized[i])

        i = j

    return result


if __name__ == "__main__":

    tests = [
        # Lỗi 1: Đúng bằng min_orders
        (["KH01", "KH01"], 2, ["KH01"]),

        # Lỗi 1: Nhiều hơn min_orders
        (["KH01", "KH01", "KH01"], 2, ["KH01"]),

        # Lỗi 2: Không chuẩn hóa mã khách hàng
        (["KH03", "kh03 ", "KH03"], 2, ["KH03"]),

        # Lỗi 3: Không sắp xếp tăng dần
        (["KH09", "KH02", "KH09", "KH02"], 1,
         ["KH02", "KH09"]),

        # Lỗi 2: Chuẩn hóa nhiều khách hàng
        (["KH01", "kh01 ", "KH02", " KH02"], 2,
         ["KH01", "KH02"]),

        # Kiểm tra kết hợp chuẩn hóa và sắp xếp
        (["KH09", "KH02", "KH09", "KH02", "KH05", "KH05"],
         1, ["KH02", "KH05", "KH09"]),

        # Danh sách rỗng
        ([], 1, [])
    ]

    print("===== KIỂM THỬ =====")

    for index, (buyers, min_orders, expected) in enumerate(tests, 1):
        actual = loyal_customers(buyers, min_orders)

        print(f"\nTest {index}")
        print("Kết quả:", actual)
        print("Mong đợi:", expected)
        print("PASS" if actual == expected else "FAIL")

    print("\n===== KIỂM TRA HIỆU NĂNG =====")

    buyers_50k = [
        f"KH{i:05d}"
        for i in range(25000)
        for _ in range(2)
    ]

    start = time.perf_counter()
    result1 = loyal_customers(buyers_50k, 2)
    time1 = time.perf_counter() - start

    start = time.perf_counter()
    result2 = loyal_customers_fast(buyers_50k, 2)
    time2 = time.perf_counter() - start

    print(f"Cách 1 - count(): {time1:.4f} giây")
    print(f"Cách 2 - sort(): {time2:.4f} giây")
    print("Hai cách cho kết quả giống nhau:", result1 == result2) 