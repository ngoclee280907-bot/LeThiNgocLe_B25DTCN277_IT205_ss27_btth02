# PHÂN TÍCH VÀ THIẾT KẾ
# Sơ đồ kế thừa:
#                BaseProduct
#                     |
#         -------------------------
#         |                       |
# ColdStorageProduct    HazardousProduct
#         |
#         |
#HybridPremiumProduct
# BaseProduct:
# Lớp trừu tượng dùng làm khuôn mẫu chung.
# Quản lý tồn kho và các chức năng dùng chung.
# HybridPremiumProduct:
# Kế thừa từ ColdStorageProduct và HazardousProduct.
# Có cả khả năng quản lý nhiệt độ và giới hạn an toàn.
# MRO của HybridPremiumProduct:
# HybridPremiumProduct
# -> ColdStorageProduct
# -> HazardousProduct
# -> BaseProduct
# -> object
# Python sẽ tìm phương thức theo thứ tự trên.
# Duck Typing:
# Hàm dispatch_to_carrier() không quan tâm
# đối tượng thuộc lớp nào, chỉ cần có
# ship_package() là có thể vận chuyển.

# TRIỂN KHAI CODE 
from abc import ABC, abstractmethod
class BaseProduct(ABC):
    warehouse_name = "Amazon Logistics"
    base_storage_fee = 5000

    def __init__(self,product_code,product_name,stock_quantity=0):
        self.product_code = product_code
        self.product_name = product_name
        self.__stock_quantity = stock_quantity

    @property
    def stock_quantity(self):
        return self.__stock_quantity

    def _set_stock_quantity(self, quantity):
        self.__stock_quantity = quantity

    @property
    def product_name(self):
        return self.__product_name

    @product_name.setter
    def product_name(self, name):
        self.__product_name = " ".join(name.split()).upper()

    @abstractmethod
    def import_stock(self, quantity):
        pass

    @abstractmethod
    def export_stock(self, quantity):
        pass

    def __add__(self, other):
        if not isinstance(other,BaseProduct):
            return NotImplemented
        return (self.stock_quantity + other.stock_quantity)

    def __lt__(self, other):
        if not isinstance(other,BaseProduct):
            return NotImplemented
        return (self.stock_quantity < other.stock_quantity)

    @staticmethod
    def validate_product_code(code):
        return len(code) == 10 and code[0].isalpha()

    @classmethod
    def update_warehouse_name(cls,new_name):
        cls.warehouse_name = new_name

    def show_info(self):
        print(f"Mã SP: {self.product_code}")
        print(f"Tên SP: {self.product_name}")
        print(f"Tồn kho: {self.stock_quantity}")

class ColdStorageProduct(BaseProduct):

    def __init__(self,product_code,product_name,required_temperature,stock_quantity=0):
        super().__init__(product_code,product_name,stock_quantity)
        self.required_temperature = required_temperature

    def import_stock(self, quantity):
        self._set_stock_quantity(self.stock_quantity + quantity)

    def export_stock(self, quantity):
        loss = quantity * 0.05
        total = quantity + loss
        if total > self.stock_quantity:
            print("Không đủ tồn kho!")
            return
        self._set_stock_quantity(self.stock_quantity - total)
        print(f"Hao hụt: {loss:.1f}")

    def apply_cooling_cost(self):
        return self.stock_quantity * 3000


class HazardousProduct(BaseProduct):
    def __init__(self,product_code,product_name,max_safety_limit,stock_quantity=0):
        super().__init__(product_code,product_name,stock_quantity)
        self.max_safety_limit = max_safety_limit

    def import_stock(self, quantity):
        if (self.stock_quantity + quantity > self.max_safety_limit):
            raise ValueError("Vượt quá giới hạn lưu kho an toàn")
        self._set_stock_quantity(self.stock_quantity + quantity)
    def export_stock(self, quantity):
        if quantity > self.stock_quantity:
            print("Không đủ tồn kho!")
            return
        self._set_stock_quantity(self.stock_quantity - quantity)

class HybridPremiumProduct(ColdStorageProduct, HazardousProduct):

    def __init__(self,product_code,product_name,required_temperature,max_safety_limit,stock_quantity=0):
        BaseProduct.__init__(self, product_code, product_name, stock_quantity)
        self.required_temperature = required_temperature
        self.max_safety_limit = max_safety_limit

    def import_stock(self, quantity):

        if (self.stock_quantity + quantity > self.max_safety_limit):
            raise ValueError("Vượt quá giới hạn lưu kho an toàn")
        self._set_stock_quantity(self.stock_quantity + quantity)
        
    def export_stock(self, quantity):
        loss = quantity * 0.05
        total = quantity + loss
        if total > self.stock_quantity:
            print("Không đủ tồn kho!")
            return
        self._set_stock_quantity(self.stock_quantity - total)

class FedExCarrier:
    def ship_package(self, product, quantity):
        product.export_stock(quantity)
        print(f"FedEx tiếp nhận {quantity} đơn vị")

class DHLCarrier:
    def ship_package(self, product, quantity):
        product.export_stock(quantity)
        print(f"DHL tiếp nhận {quantity} đơn vị")

def dispatch_to_carrier(carrier_agent,product,quantity):
    try:
        carrier_agent.ship_package(product, quantity)
        print("Xác thực đối tác thành công!")
    except AttributeError:
        print("Đơn vị vận chuyển không hợp lệ hoặc chưa ký kết hợp đồng kỹ thuật")

def main():
    product1 = HybridPremiumProduct("AMZ0012345","special vaccine",-70,200,100)
    product2 = ColdStorageProduct("AMZ9999999","beef steak", -18, 350)

    print("---------- THÔNG TIN ----------")
    product1.show_info()

    print("---------- OVERLOADING ----------")
    print(product1 < product2)
    print(product1 + product2)

    print("---------- MRO ----------")
    for cls in HybridPremiumProduct.mro():
        print(cls.__name__)

    print("---------- DUCK TYPING ----------")
    carrier = FedExCarrier()
    dispatch_to_carrier(carrier, product1, 20)

if __name__ == "__main__":
    main()