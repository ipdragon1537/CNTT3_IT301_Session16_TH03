"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    cleaned = text.strip()
    # Kiểm tra đúng 5 ký tự dạng HH:MM và chỉ chứa chữ số ASCII
    if len(cleaned) != 5 or cleaned[2] != ":" or not (
        cleaned[:2].isascii() and cleaned[:2].isdigit()
        and cleaned[3:].isascii() and cleaned[3:].isdigit()
    ):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")

    hour = int(cleaned[:2])
    minute = int(cleaned[3:])
    if not (8 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return cleaned


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    target = code.strip().upper()
    for show in shows:
        if show[0].upper() == target:
            return show
    raise ValueError(f"Không có suất {target}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    clean_code = code.strip().upper()
    if not clean_code or any(show[0].upper() == clean_code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {clean_code}")

    clean_film = film.strip()
    if not clean_film:
        raise ValueError("Tên phim không được để trống")

    clean_time = check_time(time_text)

    try:
        seats = int(str(seats_text).strip())
    except ValueError:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    if not (0 <= seats <= 200):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([clean_code, clean_film, clean_time, seats])
    return clean_code


def _comes_before(first_show, second_show, mode):
    """Trả về True nếu first_show đứng trước second_show theo mode."""
    if mode == "gio":
        return (first_show[2], first_show[0]) < (second_show[2], second_show[0])
    if mode == "ghe":
        return (-first_show[3], first_show[0]) < (-second_show[3], second_show[0])
    raise ValueError(f"Chế độ xếp không hợp lệ: {mode}")


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    # Tạo bản sao sâu từng dòng để không làm thay đổi lịch gốc
    result = [row[:] for row in shows]
    total = len(result)
    if total == 0:
        return [], 0
    if total == 1:
        return result, 1

    passes = 0
    for i in range(total - 1):
        swapped = False
        passes += 1
        for j in range(total - 1 - i):
            if _comes_before(result[j + 1], result[j], mode):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)

    try:
        qty = int(str(qty_text).strip())
    except ValueError:
        raise ValueError("Số vé phải từ 1 đến 10")
    if not (1 <= qty <= 10):
        raise ValueError("Số vé phải từ 1 đến 10")

    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= qty
    return show[3]