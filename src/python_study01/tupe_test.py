# t= tuple()  #空元组   元组只支持查询,不支持修改,,有序 支持切片
#
# t1 =(13,4,31,45,56,13,14,11,22,44)
# print(type(t1))
# # 统计元素的个数
# print(t1.count(11))
# # 查询元组的索引
# print(t1.index(56))
# #进行切片操作
# print(t1[:-1:2])
# # 一个元组中只有一个元素的时候需要在元素后加,
# t2 = (1,)
# print(type(t2))

# 解包 组包。
#
# t3 = 22,55,3,5,65,6,23   #组包
#
# # a,b,d,c,f,g,h= t3  # 解包
# # print(a,b,d,c,f,g,h)
#  # *接收剩余不确定的元素,输出是一个列表
# a,v,*b = t3
# print(a,v,b)


# 案例

# wl = 85,92,78
# lj = 92,88,95
# ss = 78,85,82
# cn = 88,78,91
#
# a,b,c= wl
# total1 = a+b+c
# w,e,r= lj
# total2 = w+e+r
# t,y,u= ss
# total3 = t+y+u
# s,d,f= cn
# total4 = s+d+f
#
# yuwen =85,92,78,88
# month =92,88,85,79
# english =78,95,82,81
# z,c,v,n = yuwen
# total5 = z+c+v+n
#
# print(f"wanglin :{total1/len(wl)}")
# print(f"lilin :{total2/len(lj)}")
# print(f"ss:{total3/len(ss)}")
#
# print(f"语文的平均分是: {total5/len(yuwen)}")
# print(f"语文最高分是:{max(yuwen)}")
# print(f"语文最低分是:{min(yuwen)}")

#定义元组中每一条数组
students = (
    ("S001", "王林", 85, 92, 78),
    ("S002", "李慕婉", 92, 88, 95),
    ("S003", "十三", 78, 85, 82),
    ("S004", "曾牛", 88, 79, 91),
    ("S005", "周轶", 95, 96, 89),
    ("S006", "王卓", 76, 82, 77),
    ("S007", "红蝶", 89, 91, 94),
    ("S008", "徐立国", 75, 69, 82),
    ("S009", "许木", 86, 89, 98),
    ("S010", "遁天", 66, 59, 72)
)
# 计算总分平均分
for id, name, chinese, math, english in students:
    total = chinese + math + english
    # .1f 取小数点后面的第一位
    print(f"学号{id},姓名{name},平均分{total / 3:.1f},总分{total}", )

    # 取各科成绩的平均分,最低分 最高分
    # 列表推倒式
Chinese = [s[2] for s in students]
math1 = [s[3] for s in students]
english1 = [s[4] for s in students]

print(f"语文的平均成绩是:{sum(Chinese) / len(Chinese)},最高分是:{max(Chinese)},最低分:{min(Chinese)}")
print(f"数学的平均成绩是:{sum(math1) / len(math1)},最高分是:{max(math1)},最低分:{min(math1)}")
print(f"英文的平均成绩是:{sum(english1) / len(english1)},最高分是:{max(english1)},最低分:{min(english1)}")

# 大于90的
for id, name, chinese, math, english in students:
    total = chinese + math + english
    pj = total / 3
    if pj > 90:
        # .1f 取小数点后面的第一位
        print(f"学号{id},姓名{name},平均分{pj:.1f}", )
