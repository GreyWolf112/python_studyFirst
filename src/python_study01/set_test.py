# #集合 可以修改 无序的,不可以重复,
# s1 = set()    #空集合
# print(s1)
# print(type(s1))
# # 会自动去重
# s3 = {11, 33, 56, 34, 56, 34, 576}
# print(s3)
# # add 在集合中添加元素 随机位添加 无序排列
# s3.add(22)
# s3.add(101)
# print(s3)
# # remove  删除指定元素
# s3.remove( 576)
# print(s3)
# #。pop 随机删除某个元素
# s3.pop()
# print(s3)
# # clear 清空集合
# s3.clear()
# print(s3)
#
# s4 = {111, 303, 596, 4, 65, 34, 576}
# s5 = {11, 33, 56, 34, 56, 34, 576}
# #  difference 求差集  ,  s4集合中有的但是在s5集合中没有的元素
# print(s4.difference(s5))
# # **  symmetric_difference  对称差 两边独有的元素合在一起，去掉共有的**
# print(s4.symmetric_difference(s5))
#  # union 并集 ,将其他集合中的元素合并到一个集合中,自动去掉重复的
# print(s4.union(s5,s3))
# # intersection  交集  求集合中共有的元素
# print(s4.intersection(s5))

# 选修足球学生名单
football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}

# 选修篮球学生名单
basketball_set = {"张铁", "墨居仁","王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}

# 选修法语学生名单
french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子",  "红蝶", "厉飞雨", "韩立", "曾牛"}

# 选修艺术学生名单
art_set = { "遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}


#同时选修了法语和艺术

# print(french_set.intersection(art_set))
#
# # 同时选秀了四门
# #方式一:使用集合方法求并集
# print(football_set.intersection(basketball_set,football_set,art_set))
# #方式二 : 使用运算符求并集 &
# print(football_set & basketball_set & art_set & french_set)
# # 同时选了足球但是没有篮球的学生  求差集
# #方式一: 使用集合的方法
# print(football_set.difference(basketball_set))
# #方式二 :使用集合推倒式,组成一个新表
# print( {s for s in football_set if s not in basketball_set})
# #方式三: 使用运算符也可以求差集  -
# print(football_set - basketball_set)
#方式一:使用集合方法进行求并集
student = football_set.union(basketball_set,french_set,art_set)
#方式二: 多个集合之间可以用|进行求并集
student1 = football_set| basketball_set|french_set|art_set
print(student)
print(student1)
kecheng = [*french_set,*art_set,*football_set,*basketball_set]

for name in student:
    print(f" {name}, {kecheng.count(name)}")

