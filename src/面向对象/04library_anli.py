from abc import ABC, abstractmethod


class Book:
    def __init__(self, book_id, title, author, total_num):
        self.book_id = book_id  # 书籍id
        self.title = title  # 书名
        self.author = author  # 作者
        self.total_num = total_num  # 总数
        self.__available_num = total_num  # 剩余可借

    # 借书
    def borrow(self):
        # 判断当前的书籍还能不能借
        """
        借书
        :return: True 借到书,False未借到书
        """
        if self.__available_num > 0:
            self.__available_num -= 1
            return True
        return False

    # 还书
    def return_book(self):
        self.__available_num += 1

    def __repr__(self) -> str:
        return f'书籍编号:{self.book_id} | 书名:{self.title}| 作者:{self.author}| 总数:{self.total_num}| 剩余可用数量:{self.__available_num}'


# abc 抽象类,在类中,未完整的结构,有一部分功能未实现,需要在子类中实现可以使用
# 抽象类不可用直接创建对象,必须子类实现才可以
class Member(ABC):
    def __init__(self, name, iD, password):
        self.name = name
        self.iD = iD
        self.__password = password
        self.__book_list = []  # 借阅列表

    # 外层想使用私有属性,可以写一个方法对外使用
    def get_password(self):
        return self.__password

    def get_book_list(self):
        return self.__book_list

    # 会员最大借阅的数量
    @abstractmethod
    # 强制子类进行重写方法才可以使用
    def get_max_limit(self) -> int:
        pass

    # 借书
    def borrow_book(self, book: Book):
        # 借书是否已经达到上限
        if len(self.__book_list) >= self.get_max_limit():
            print("借书已达上限,请升级VIP会员~")
            return False
        # 是否可以借书
        if book.borrow():
            self.__book_list.append(book)
            print(f"恭喜成功借到{book.title}")
            return True
        else:
            print("当前已无书籍,请重试~")
            return False

    # 还书
    def return_book(self, book: Book):
        if book in self.__book_list:
            book.return_book()
            self.__book_list.remove(book)
            return True
        else:
            print("当前未接此书~")
            return False


# 普通会员
class NormalMember(Member):
    def get_max_limit(self) -> int:
        return 3


# VIP会员
class VipMember(Member):
    def __init__(self, name, iD, password, vip_leave):
        super().__init__(name, iD, password)
        self.vip_leave = vip_leave

    def get_max_limit(self) -> int:
        return 6 + self.vip_leave


class LibrarySystem:
    def __init__(self):
        # 书籍信息,使用字典的形式创建书籍的类对象
        self.books = {
            "1001": Book("1001", "《Python 教程》", "王林", 5),
            "1002": Book("1002", "《C++ 教程》", "李慕婉", 3),
            "1003": Book("1003", "《Java 教程》", "莫厉海", 2),
            "1004": Book("1004", "《C 教程》", "三毛", 1),
            "1005": Book("1005", "《JavaScript 教程》", "张三", 4)
        }
        self.members = {
            "N001": NormalMember("N001", "张三", "668001"),
            "N002": NormalMember("N002", "李四", "668002"),
            "N003": NormalMember("N003", "王五", "668003"),
            "V001": VipMember("V001", "赵六", "669001", 1),
            "V002": VipMember("V002", "孙七", "669002", 2),
            "V003": VipMember("V003", "周八", "669003", 3),
            "V004": VipMember("V004", "吴九", "669004", 4)
        }
        # 当前登录的会员
        self.current_member: Member | None = None

    def login(self):
        print('欢迎登录')
        while True:
            member_id = input("请输入会员帐号~")

            member_password = input("请输入会员密码~")
            if member_id == "" or member_password == "":
                print("帐号密码不可为空~,请重新输入~")
                continue
            m = self.members[member_id]

            if member_id in self.members and member_password == m.get_password():

                self.current_member = m
                print(f"登录成功~,欢迎{m.name}")
                return True
            else:
                print("登录失败,请检查帐号密码错误~")
                continue

    # 借书操作
    def hand_borrow_book(self):
        print("书籍列表如下:")
        for book in self.books.values():
            print(book)

        book_id = input("请输入需要借书的编号~")
        if book_id not in self.books:
            print("您当前借的书籍不存在,请重新输入~")
        else:
            # 当前登录的会员进行借书
            self.current_member.borrow_book(self.books.get(book_id))  # type:ignore    忽略异常

    # 还书
    def hand_return_book(self):
        print("已借书籍列表如下:")
        # 当前会员借阅的书籍列表,booklist是一个字典形式的列表
        book_list = self.current_member.get_book_list()  # type:ignore    忽略异常  book对象

        if len(book_list) == 0:
            print("您当前还未借书~")
        for book in book_list:  # type:ignore    忽略异常
            print(book)
        book_id = input("请输入需要还书的编号~")
        # 当前的books是书籍列表的对象
        for books in book_list:
            if books.book_id == book_id:
                self.current_member.return_book(books)  # type:ignore    忽略异常
                print("还书成功~")
                return
        print("输入有误~")

    # 查询书籍
    def search_book(self):
        # 当前会员借阅的书籍列表,booklist是一个字典形式的列表
        book_list = self.current_member.get_book_list()  # type:ignore    忽略异常  book对象

        if len(book_list) == 0:
            print("您当前还未借书~")
        for book in book_list:  # type:ignore    忽略异常
            print(book)

    def run_book_system(self):
        if self.login():
            while True:
                print("欢迎进入图书管理系统~")
                print('1  借书')
                print('2  还书')
                print('3  查询借阅的书籍')
                print('4  退出')
                choice = input("请输入要做的操作")
                match choice:
                    case "1":
                        self.hand_borrow_book()
                    case "2":
                        self.hand_return_book()
                    case "3":
                        self.search_book()
                    case "4":
                        print("bye~")
                        break
                    case _:
                        print("输入的有误,请重新输入~")


ls = LibrarySystem()
ls.run_book_system()
# if __name__ == "__main__":
#     m1 = NormalMember("ddd", "1", "1234")
#     print(m1.get_max_limit())
