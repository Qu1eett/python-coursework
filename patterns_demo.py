from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Computer:
    cpu: str
    ram_gb: int
    storage: str
    gpu: str
    accessories: tuple[str, ...]


class ComputerBuilder:
    def __init__(self):
        self.cpu = ""
        self.ram_gb = 0
        self.storage = ""
        self.gpu = "встроенная"
        self.accessories = []

    def with_cpu(self, value):
        self.cpu = value
        return self

    def with_ram(self, value):
        self.ram_gb = value
        return self

    def with_storage(self, value):
        self.storage = value
        return self

    def with_gpu(self, value):
        self.gpu = value
        return self

    def add_accessory(self, value):
        self.accessories.append(value)
        return self

    def build(self):
        if not self.cpu or self.ram_gb <= 0 or not self.storage:
            raise ValueError("Укажите процессор, ОЗУ и накопитель")
        return Computer(self.cpu, self.ram_gb, self.storage, self.gpu, tuple(self.accessories))


class Behavior(Protocol):
    def perform(self) -> str: ...


class MeowStrategy:
    def perform(self):
        return "мяукает"


class FlyStrategy:
    def perform(self):
        return "летит"


class WalkStrategy:
    def perform(self):
        return "идёт пешком"


class Animal:
    def __init__(self, name, behavior: Behavior):
        self.name = name
        self.behavior = behavior

    def act(self):
        return f"{self.name} {self.behavior.perform()}"


class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, MeowStrategy())


class Parrot(Animal):
    def __init__(self, name):
        super().__init__(name, FlyStrategy())


if __name__ == "__main__":
    builder = ComputerBuilder().with_cpu("Ryzen 5").with_ram(16)
    computer = builder.with_storage("SSD 1 ТБ").with_gpu("RX 6600").add_accessory("Wi-Fi").build()
    builder.add_accessory("Кардридер")
    assert computer.accessories == ("Wi-Fi",)
    print(computer)
    cat, parrot = Cat("Барсик"), Parrot("Кеша")
    print(cat.act())
    print(parrot.act())
    parrot.behavior = WalkStrategy()
    print(parrot.act())
