# def circle(r):
#       """
#       该函数用于计算圆的州长和面积
#       :param r: 圆的颁半径
#       :return: 圆的周长,圆的面积
#       """
#       leng = 3.14*r**2
#       zhou =3.14* r* 2
#       #round 内置函数,进行四舍五入,保留几位小数点,于元组的形式进行返回
#
#       return round(leng,1),round(zhou,1)
#
#
# l,w = circle(10)
# print(l)
# print(w)

# __name__ 表示模块的名称, 当前模块直接运行 输出的结果就是main,如果导入当前的模块,输出的值就是文件名

if __name__ == '__main__':


   def string(a):
    """
    计算传入字母中的个数
    :param a:  传入的字母
    :return: 返回个数
    """
    b = "aeiouAEIEO"
    count = 0
    for s in a:
        if s in b:
            count += 1
    return count


   print(string("hello ae"))

def score(student_score):
    """
    计算高考成绩中的最低风最高峰,平均分
    :param student_score: 学生成绩
    :return: 最低风最高峰,平均分
    """
    max_score = max(student_score)
    min_score = min(student_score)
    adv = round(sum(student_score) / len(student_score), 1)

    return max_score, min_score, adv


max1, min1, abv1 = score([650, 612, 555, 440, 300])
print(max1, min1, abv1)
