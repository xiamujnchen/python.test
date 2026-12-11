# -*- coding: utf-8 -*-
"""
实验十 面向对象程序设计 - 任务2
定义父类与子类，演示继承和方法重写。
子类继承父类属性与方法，并重写 speak() 方法体现各自特征。
"""


class Animal:
    """父类：动物"""

    def __init__(self, name):
        """构造方法：保存动物名字"""
        self.name = name

    def eat(self):
        """父类方法：所有动物都会吃东西"""
        print(f"{self.name} 正在吃东西")

    def speak(self):
        """父类方法：动物发出声音（由子类重写）"""
        print(f"{self.name} 发出声音")


class Dog(Animal):
    """子类：狗，继承自动物"""

    def speak(self):
        """重写父类方法：狗的叫声"""
        print(f"{self.name}（狗）：汪汪汪")

    def show(self):
        """演示 super()：先调用父类方法，再调用子类重写方法"""
        super().speak()
        self.speak()


class Cat(Animal):
    """子类：猫，继承自动物"""

    def speak(self):
        """重写父类方法：猫的叫声"""
        print(f"{self.name}（猫）：喵喵喵")


def main():
    """主函数：演示继承与方法重写"""
    print("===== 继承与方法重写测试 =====")
    dog = Dog("小黑")
    cat = Cat("咪咪")

    # 继承：子类对象可以直接调用父类方法
    print("--- 调用父类继承而来的 eat() 方法 ---")
    dog.eat()
    cat.eat()

    # 重写：子类对象调用的是自己重写后的方法
    print("\n--- 调用重写后的 speak() 方法 ---")
    dog.speak()
    cat.speak()

    # super()：在子类中调用父类方法
    print("\n--- 通过 super() 调用父类 speak() ---")
    dog.show()


if __name__ == "__main__":
    main()
