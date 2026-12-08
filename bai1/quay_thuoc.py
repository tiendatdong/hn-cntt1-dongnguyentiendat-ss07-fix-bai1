
import re


class DrugArray:
    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.copies = 0
        self.checks = 0

    def size(self):
        return self._size

    def capacity(self):
        return self._capacity

    def get(self, index):
        if index < 0 or index >= self._size:
            raise IndexError("Vị trí không hợp lệ")
        return self._data[index]

    def _resize(self, new_capacity):
        new_data = [None] * new_capacity

        for i in range(self._size):
            new_data[i] = self._data[i]
            self.copies += 1

        self._data = new_data
        self._capacity = new_capacity

    def append(self, drug):
        if self._size == self._capacity:
            self._resize(self._capacity * 2)

        self._data[self._size] = drug
        self._size += 1

    def find(self, code):
        self.checks = 0
        code = code.strip().upper()

        for i in range(self._size):
            self.checks += 1

            if self._data[i][0] == code:
                return i

        return None

    def items(self):
        result = []

        for i in range(self._size):
            result.append(self._data[i])

        return result


def make_shelf():
    shelf = DrugArray()

    shelf._capacity = 4
    shelf._data = [None] * shelf._capacity

    shelf._data[0] = ["LC101", "Panadol Extra", 24]
    shelf._data[1] = ["LC102", "Berberin", 15]
    shelf._data[2] = ["LC103", "Vitamin C 500mg", 40]

    shelf._size = 3

    return shelf


def receive(shelf, code, name, quantity):
    code = code.strip().upper()
    name = name.strip()

    if re.fullmatch(r"LC\d{3}", code) is None:
        raise ValueError("Mã thuốc phải có dạng LC và 3 chữ số")

    try:
        quantity = int(quantity)

        if quantity <= 0:
            raise ValueError

    except (ValueError, TypeError):
        raise ValueError("Số hộp phải là số nguyên dương")

    index = shelf.find(code)

    if index is not None:
        drug = shelf.get(index)
        drug[2] += quantity

        return "cộng", drug

    if not name:
        raise ValueError("Tên thuốc không được để trống")

    drug = [code, name, quantity]
    shelf.append(drug)

    return "thêm", drug


def sell(shelf, code, quantity):
    code = code.strip().upper()

    if re.fullmatch(r"LC\d{3}", code) is None:
        raise ValueError("Mã thuốc phải có dạng LC và 3 chữ số")

    try:
        quantity = int(quantity)

        if quantity <= 0:
            raise ValueError

    except (ValueError, TypeError):
        raise ValueError("Số hộp phải là số nguyên dương")

    index = shelf.find(code)

    if index is None:
        raise ValueError(f"Không có thuốc {code}")

    drug = shelf.get(index)

    if quantity > drug[2]:
        raise ValueError(f"Không đủ hàng: còn {drug[2]} hộp")

    drug[2] -= quantity

    return drug
