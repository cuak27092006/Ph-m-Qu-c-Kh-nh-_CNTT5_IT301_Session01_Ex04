SUPPORTED = ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)"]


def halvings(n):
    dem = 0

    while n > 1:
        n = n // 2
        dem += 1

    return dem


def normalize(complexity):
    complexity = complexity.strip()
    complexity = complexity.lower()
    complexity = complexity.replace(" ", "")
    complexity = complexity.replace("²", "^2")

    if complexity == "o(1)":
        return "O(1)"
    elif complexity == "o(logn)":
        return "O(log n)"
    elif complexity == "o(n)":
        return "O(n)"
    elif complexity == "o(nlogn)":
        return "O(n log n)"
    elif complexity == "o(n^2)":
        return "O(n^2)"

    return None


def estimate_steps(complexity, n):
    complexity = normalize(complexity)

    if complexity is None or n <= 0:
        return None

    if complexity == "O(1)":
        so_buoc = 1

    elif complexity == "O(log n)":
        so_buoc = halvings(n)

    elif complexity == "O(n)":
        so_buoc = n

    elif complexity == "O(n log n)":
        so_buoc = n * halvings(n)

    elif complexity == "O(n^2)":
        so_buoc = n * n

    if so_buoc < 1:
        so_buoc = 1

    return so_buoc


def growth_ratio(complexity, n1, n2):
    buoc_1 = estimate_steps(complexity, n1)
    buoc_2 = estimate_steps(complexity, n2)

    if buoc_1 is None or buoc_2 is None:
        return None

    return round(buoc_2 / buoc_1, 1)


def fits_window(complexity, n, steps_per_second, seconds):
    complexity_chuan = normalize(complexity)

    if complexity_chuan is None:
        complexity_hien_thi = complexity.strip()
        return f"Không hỗ trợ độ phức tạp {complexity_hien_thi}."

    if n <= 0:
        return "Số lượng dữ liệu phải lớn hơn 0."

    so_buoc = estimate_steps(complexity_chuan, n)
    so_buoc_cho_phep = steps_per_second * seconds

    if so_buoc <= so_buoc_cho_phep:
        return (
            f"Kịp: cần khoảng {so_buoc} bước, "
            f"khung giờ cho phép {so_buoc_cho_phep} bước."
        )

    vuot = so_buoc - so_buoc_cho_phep

    return (
        f"Không kịp: cần khoảng {so_buoc} bước, "
        f"vượt {vuot} bước."
    )