from abc import ABC, abstractmethod


class Equipment(ABC):
    @abstractmethod
    def calculate_total_damage(self):
        pass


class Weapon(Equipment):

    def __init__(
        self,
        name,
        base_damage,
        upgrade_level=0
    ):
        self.name = name.title()
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return (
            self.base_damage +
            self.upgrade_level * 10
        )

    def __gt__(self, other):

        if not isinstance(other, Equipment):
            print(
                "Chỉ có thể dung hợp/so sánh giữa các trang bị!"
            )
            return False

        return (
            self.calculate_total_damage()
            >
            other.calculate_total_damage()
        )

    def __add__(self, other):

        if not isinstance(other, Equipment):
            print(
                "Chỉ có thể dung hợp/so sánh giữa các trang bị!"
            )
            return None

        new_name = (
            f"Fusion({self.name} + {other.name})"
        )

        new_damage = (
            self.base_damage +
            other.base_damage
        )

        new_level = (
            self.upgrade_level +
            other.upgrade_level
        )

        return Weapon(
            new_name,
            new_damage,
            new_level
        )


class MagicMixin:

    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        print(
            f"{self.name} đang phát sáng ma thuật!"
        )


class MagicSword(Weapon, MagicMixin):

    def __init__(
        self,
        name,
        base_damage,
        upgrade_level,
        magic_power
    ):

        Weapon.__init__(
            self,
            name,
            base_damage,
            upgrade_level
        )

        MagicMixin.__init__(
            self,
            magic_power
        )

    def calculate_total_damage(self):
        return (
            self.base_damage +
            self.upgrade_level * 10 +
            self.magic_power
        )


def get_positive_int(message):

    while True:

        try:
            value = int(input(message))

            if value <= 0:
                print(
                    "Giá trị phải lớn hơn 0!"
                )
                continue

            return value

        except ValueError:
            print(
                "Vui lòng nhập số hợp lệ!"
            )


def display_inventory(inventory):

    print(
        "\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---"
    )

    if not inventory:
        print(
            "Kho vũ khí hiện đang trống."
        )
        print(
            "Vui lòng rèn vũ khí bằng "
            "Chức năng 2 hoặc Chức năng 3."
        )
        return

    print(
        f"{'STT':<6}"
        f"{'Tên vũ khí':<30}"
        f"{'Loại':<15}"
        f"{'Cấp':<8}"
        f"{'Sát thương tổng'}"
    )

    print("-" * 80)

    for index, item in enumerate(
        inventory,
        start=1
    ):

        weapon_type = type(item).__name__

        print(
            f"{index:<6}"
            f"{item.name:<30}"
            f"{weapon_type:<15}"
            f"{item.upgrade_level:<8}"
            f"{item.calculate_total_damage()}"
        )


inventory = []

while True:

    print(
        "\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ====="
    )
    print("1. Xem kho vũ khí")
    print("2. Rèn Vũ khí Vật lý")
    print("3. Rèn Kiếm Ma Thuật")
    print("4. Thẩm định vũ khí")
    print("5. Dung hợp vũ khí")
    print("6. Thoát game")
    print("=" * 40)

    choice = input(
        "Chọn chức năng (1-6): "
    )

    if choice == "1":

        display_inventory(inventory)

    elif choice == "2":

        print(
            "\n--- RÈN VŨ KHÍ VẬT LÝ ---"
        )

        name = input(
            "Nhập tên vũ khí: "
        )

        damage = get_positive_int(
            "Nhập sát thương gốc: "
        )

        level = get_positive_int(
            "Nhập cấp cường hóa: "
        )

        weapon = Weapon(
            name,
            damage,
            level
        )

        inventory.append(weapon)

        print(
            "\n>> Rèn vũ khí vật lý thành công!"
        )

        print(
            f"Tên vũ khí: {weapon.name}"
        )

        print("Loại: Weapon")

        print(
            f"Cấp cường hóa: "
            f"{weapon.upgrade_level}"
        )

        print(
            f"Sát thương tổng: "
            f"{weapon.calculate_total_damage()}"
        )

    elif choice == "3":

        print(
            "\n--- RÈN KIẾM MA THUẬT ---"
        )

        name = input(
            "Nhập tên kiếm ma thuật: "
        )

        damage = get_positive_int(
            "Nhập sát thương gốc: "
        )

        level = get_positive_int(
            "Nhập cấp cường hóa: "
        )

        magic_power = get_positive_int(
            "Nhập sức mạnh phép thuật: "
        )

        sword = MagicSword(
            name,
            damage,
            level,
            magic_power
        )

        inventory.append(sword)

        print(
            "\n>> Rèn kiếm ma thuật thành công!"
        )

        print(
            f"Tên vũ khí: {sword.name}"
        )

        print("Loại: MagicSword")

        print(
            f"Cấp cường hóa: "
            f"{sword.upgrade_level}"
        )

        print(
            f"Sát thương gốc: "
            f"{sword.base_damage}"
        )

        print(
            f"Sức mạnh phép thuật: "
            f"{sword.magic_power}"
        )

        print(
            f"Sát thương tổng: "
            f"{sword.calculate_total_damage()}"
        )

    elif choice == "4":

        print(
            "\n--- THẨM ĐỊNH VŨ KHÍ ---"
        )

        if len(inventory) < 2:

            print(
                "Cần ít nhất 2 vũ khí "
                "trong kho để thẩm định!"
            )

            continue

        first = inventory[0]
        second = inventory[1]

        print(
            f"Vũ khí thứ nhất:\n"
            f"{first.name} | "
            f"Loại: {type(first).__name__} | "
            f"Sát thương: "
            f"{first.calculate_total_damage()}"
        )

        print()

        print(
            f"Vũ khí thứ hai:\n"
            f"{second.name} | "
            f"Loại: {type(second).__name__} | "
            f"Sát thương: "
            f"{second.calculate_total_damage()}"
        )

        if first > second:

            print(
                f"\nKết quả: "
                f"{first.name} mạnh hơn "
                f"{second.name}."
            )

        elif second > first:

            print(
                f"\nKết quả: "
                f"{second.name} mạnh hơn "
                f"{first.name}."
            )

        else:

            print(
                "\nKết quả: Hai vũ khí "
                "có sức mạnh ngang nhau."
            )

    elif choice == "5":

        print(
            "\n--- DUNG HỢP VŨ KHÍ ---"
        )

        if len(inventory) < 2:

            print(
                "Cần ít nhất 2 vũ khí "
                "trong kho để dung hợp!"
            )

            continue

        first = inventory[0]
        second = inventory[1]

        print(
            "Đang dung hợp 2 vũ khí "
            "đầu tiên trong kho..."
        )

        print(
            f"\nVũ khí 1: "
            f"{first.name} | "
            f"Cấp: {first.upgrade_level} | "
            f"Sát thương: "
            f"{first.calculate_total_damage()}"
        )

        print(
            f"Vũ khí 2: "
            f"{second.name} | "
            f"Cấp: {second.upgrade_level} | "
            f"Sát thương gốc: "
            f"{second.base_damage}"
        )

        new_weapon = first + second

        inventory.pop(0)
        inventory.pop(0)

        inventory.append(new_weapon)

        print(
            "\n>> Dung hợp vũ khí thành công!"
        )

        print(
            f"Đã xóa khỏi kho: "
            f"{first.name}"
        )

        print(
            f"Đã xóa khỏi kho: "
            f"{second.name}"
        )

        print(
            f"\nVũ khí mới: "
            f"{new_weapon.name}"
        )

        print("Loại: Weapon")

        print(
            f"Cấp cường hóa: "
            f"{new_weapon.upgrade_level}"
        )

        print(
            f"Sát thương tổng: "
            f"{new_weapon.calculate_total_damage()}"
        )

    elif choice == "6":

        print(
            "Thoát Lò Rèn. "
            "Hẹn gặp lại Anh hùng!"
        )
        break

    else:

        print(
            "Lựa chọn không hợp lệ!"
        )