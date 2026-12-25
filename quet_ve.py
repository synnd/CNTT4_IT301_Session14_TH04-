
"""Quét vé vào phòng chiếu Lotte Cinema."""


def make_show():
    """Vé của suất chiếu mẫu: mã vé -> ghế, theo thứ tự bán."""
    return {
        "LT1001": "F07",
        "LT1002": "F08",
        "LT1003": "G01",
        "LT1004": "G02",
        "LT1005": "H10",
        "LT1006": "H11",
        "LT1007": "A01",
        "LT1008": "A02"
    }


def scan(tickets, scanned, code_text):
    """Quét một vé; trả ghế."""

    code = code_text.strip().upper()

    # Kiểm tra vé có thuộc suất chiếu không
    if code not in tickets:
        raise ValueError(
            f"Vé không thuộc suất chiếu này: {code}"
        )

    # Kiểm tra vé đã quét chưa
    if code in scanned:
        raise ValueError(
            f"Vé {code} đã quét, ghế {tickets[code]}"
        )

    # Đánh dấu vé đã quét
    scanned.add(code)

    return tickets[code]


def refund(tickets, scanned, code_text):
    """Hoàn vé chưa quét; trả ghế được trả lại."""

    code = code_text.strip().upper()

    # Kiểm tra vé tồn tại
    if code not in tickets:
        raise ValueError(
            f"Vé không thuộc suất chiếu này: {code}"
        )

    # Không cho hoàn vé đã quét
    if code in scanned:
        raise ValueError("Vé đã quét, không hoàn được")

    # Lấy ghế trước khi xóa vé
    seat = tickets[code]

    # Xóa vé khỏi suất chiếu
    del tickets[code]

    return seat


def arrived_line(tickets, scanned):
    """Dòng 'Đã vào k/n khách'."""

    return f"Đã vào {len(scanned)}/{len(tickets)} khách"


def not_arrived(tickets, scanned):
    """List 'mã (ghế)' của vé chưa quét, theo thứ tự bán."""

    result = []

    for code, seat in tickets.items():
        if code not in scanned:
            result.append(f"{code} ({seat})")

    return result
