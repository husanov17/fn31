users = ['Toxir', 'sobir']

print(users[0])


def say_hello(name: str) -> str:
    return f"Asalomu aleykum {name}"

print(say_hello("Murodjon"))


class Car:
    def __init__(self, model: str, brand: str, price: int, color: str):
        self.model = price
        self.brand = brand
        self.price = price
        self.color = color
        
    def to_dict(self) -> dict:
        return self.__dict__