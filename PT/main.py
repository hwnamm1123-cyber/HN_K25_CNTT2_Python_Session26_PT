import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from abc import ABC, abstractmethod

class Champion(ABC):
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id.strip().upper()
        self.name = name.strip()

        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

        @abstractmethod
        def calculate_skill_damage(self):
            pass

        def get_combat_power(self):
            return int(self.base_hp + (self.calculate_skill_damage() * 1.5))
        
        def __add__(self, other):
            if isinstance(other, Champion):
                return self.get_combat_power() + other.get_combat_power()
            elif isinstance(other, (int, float)):
                return self.get_combat_power() + other
            return NotImplemented

        def __radd__(self, other):
            return self.__add__(other)

        def __gt__(self, other):
            if not isinstance(other, Champion):
                return NotImplemented
            return self.get_combat_power() > other.get_combat_power()

class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus if shield_bonus >= 0 else 0

    def calculate_skill_damage(self):
        return float(self.base_atk * 2 + self.shield_bonus)
    
class Mage(Champion):
    
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power if ability_power > 0 else 1.0

    def calculate_skill_damage(self) -> float:
        return float(self.base_atk * self.ability_power)
    
class AutoBattlerManager:
    def __init__(self):
        self.champion_pool = {
            "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
            "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
            "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 2.5)
        }

    def show_champion_pool(self):
        print("DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG")
        print(f"{'Mã'} | {'Tên tướng'} | {'Hệ'} | {'HP'} | {'ATK'} | {'Chỉ số riêng'} | {'Chiến lực'}")

        for c in self.champion_pool.values():
            role = "Warrior" if isinstance(c, Warrior) else "Mage"
            specific_stat = f"Armor: {c.shield_bonus}" if isinstance(c, Warrior) else f"Mana (AP): {c.ability_power}"
            print(f"{c.champion_id} | {c.name} | {role} | {c.base_hp} | {c.base_atk} | {specific_stat} | {c.get_combat_power()}")

    def create_champion(self):
        print("TẠO TƯỚNG MỚIMỠI")
        print("1. Hệ Chiến Binh (Warrior)")
        print("2. Hệ Pháp Sư (Mage)")
        choice = input("Chọn hệ tướng (1-2): ").strip()
        
        if choice not in ["1", "2"]:
            print("Lựa chọn hệ tướng không hợp lệ!")
            return

        c_id = input("Nhập mã tướng: ").strip().upper()
        if c_id in self.champion_pool:
            print(f"Mã tướng [{c_id}] đã tồn tại trong bể tướng!")
            return

        name = input("Nhập tên tướng: ").strip()
        try:
            hp = int(input("Nhập HP: "))
            atk = int(input("Nhập ATK: "))
            
            if choice == "1":
                armor = int(input("Nhập Armor: "))
                new_champ = Warrior(c_id, name, hp, atk, armor)
                role_name = "Warrior"
            else:
                ap = float(input("Nhập Hệ số phép thuật: "))
                new_champ = Mage(c_id, name, hp, atk, ap)
                role_name = "Mage"
                
            self.champion_pool[c_id] = new_champ
            print(f"Thêm tướng {role_name} thành công!")
            print(f"Mã: {new_champ.champion_id} | Tên: {new_champ.name} | Chiến lực: {new_champ.get_combat_power()}")
            
        except ValueError:
            print("Vui lòng nhập đúng định dạng số cho các chỉ số!")

    def compare_champions(self):
        print("SO SÁNH SỨC MẠNH 2 QUÂN CỜ")
        id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
        id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

        if id1 not in self.champion_pool or id2 not in self.champion_pool:
            print("Một hoặc cả hai mã tướng nhập vào không tồn tại trong hệ thống!")
            return

        c1 = self.champion_pool[id1]
        c2 = self.champion_pool[id2]

        role1 = "Warrior" if isinstance(c1, Warrior) else "Mage"
        role2 = "Warrior" if isinstance(c2, Warrior) else "Mage"

        print("Thông tin so sánh:")
        print(f"{c1.champion_id} - {c1.name} | Hệ: {role1} | Chiến lực: {c1.get_combat_power()}")
        print(f"{c2.champion_id} - {c2.name} | Hệ: {role2} | Chiến lực: {c2.get_combat_power()}")

        if c1 > c2:
            print(f"Kết quả: {c1.champion_id} - {c1.name} MẠNH HƠN {c2.champion_id} - {c2.name}.")
        elif c2 > c1:
            print(f"Kết quả: {c2.champion_id} - {c2.name} MẠNH HƠN {c1.champion_id} - {c1.name}.")
        else:
            print("Kết quả: Hai quân cờ có chiến lực CÂN BẰNG NHAU.")

    def calculate_team_power(self):
        print("TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN")
        raw_input = input("Nhập danh sách mã tướngy: ")
        
        input_ids = [i.strip().upper() for i in raw_input.split(",") if i.strip()]
        
        if not input_ids:
            print("Đội hình rỗng!")
            return

        team_list = []
        print("Danh sách đội hình:")
        count = 1
        
        for c_id in input_ids:
            if c_id not in self.champion_pool:
                print(f"Mã tướng [{c_id}] không hợp lệ, bỏ qua!")
                continue
            
            champ = self.champion_pool[c_id]
            team_list.append(champ)
            print(f"{count}. {champ.champion_id} - {champ.name} | Chiến lực: {champ.get_combat_power()}")
            count += 1

        if not team_list:
            print("Không có tướng hợp lệ nào trong đội hình để tính toán.")
            return

        total_power = sum(team_list)
        
        print(f"ổng chiến lực đội hình: {total_power}")

def main():
    manager = AutoBattlerManager()
    
    try:
        pass
    except TypeError:
        pass

    while True:
        print("   RIKKEI RPG - AUTO-BATTLER MANAGER MENU")
        print("1. Hiển thị bể tướng hiện có")
        print("2. Thêm quân cờ mới")
        print("3. So sánh sức mạnh 2 quân cờ")
        print("4. Tính tổng chiến lực Đội Hình Ra Sân")
        print("5. Thoát chương trình")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            manager.show_champion_pool()
        elif choice == "2":
            manager.create_champion()
        elif choice == "3":
            manager.compare_champions()
        elif choice == "4":
            manager.calculate_team_power()
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng Rikkei RPG")
            break
        else:
            print("Lựa chọn sai quy định")

if __name__ == "__main__":
    main()