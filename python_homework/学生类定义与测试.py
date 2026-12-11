# -*- coding: utf-8 -*-
"""
实验十 面向对象程序设计 - 任务1
定义 Student 类，包含属性和方法，并创建对象测试。
演示类属性、实例属性、构造方法与实例方法的使用。
"""


class Student:
    """学生类：演示属性、封装与方法的定义"""

    school = "光明中学"  # 类属性：所有学生共享

    def __init__(self, name, age, score):
        """构造方法：初始化姓名、年龄、成绩等实例属性"""
        self.name = name
        self.age = age
        self.score = score

    def study(self, course):
        """实例方法：模拟学生学习某门课程"""
        print(f"{self.name} 正在学习 {course}")

    def get_grade(self):
        """实例方法：根据成绩返回等级"""
        if self.score >= 90:
            return "优秀"
        elif self.score >= 80:
            return "良好"
        elif self.score >= 60:
            return "及格"
        return "不及格"


def main():
    """主函数：创建学生对象并测试各项功能"""
    print("===== 学生类测试 =====")
    s1 = Student("张三", 15, 92)
    s2 = Student("李四", 14, 76)

    print(f"学校（类属性）：{Student.school}")
    print(f"{s1.name}：年龄 {s1.age}，成绩 {s1.score}，等级 {s1.get_grade()}")
    print(f"{s2.name}：年龄 {s2.age}，成绩 {s2.score}，等级 {s2.get_grade()}")

    s1.study("数学")
    s2.study("英语")

    # 修改实例属性，观察类属性不受影响
    s1.school = "育才中学"
    print("\n修改 s1 的学校后：")
    print(f"s1 学校：{s1.school}，s2 学校：{s2.school}，类属性：{Student.school}")


if __name__ == "__main__":
    main()
