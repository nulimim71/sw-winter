"""def add(a,b):
    return (a+b)
result = add(10, 25)
print(result)
"""
from idlelib.debugger_r import restart_subprocess_debugger

"""
def calculate_damdage(power, defense):
    return defense-power
result = calculate_damdage(35,  50)
print(result)

#4번 실습
score = int(input())
grade = " "

if score >= 90:
    grade = "A"
elif score>= 50:
    grade = chr(ord("A")+(109-score)//20)
else:
    grade = "D"
print(grade)







hp = 100
def sample():
    hp = 30
    print("함수 안의 hp", hp)

sample()
print("함수 밖의 hp", hp)



#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
def number(num1, num2):
    return(num1+num2)
result = number(10,10)
print(result)

def calculate_heal(hp, amount):
    return
#4번 실습
score = int(input())
grade = " "

if score >= 90:
    grade = "A"
elif score>= 50:
    grade = chr(ord("A")+(109-score)//20)
else:
    grade = "D"
print(grade)
"""
def add(num1, num2):
    result = num1 + num2
    return result
def is_even(number):
    if number  % 2 == 0:
        return True
    else:
        return False

def calculate_heal(hp,amount):
    heal_result = hp + amount
    if heal_result >= 100:
        heal_result = 100
        return heal_result
    else:
        return heal_result

def get_avg(scores):
#스코어가 리스트일 것이다 라고 예측하고 개발
    sum = 0

    for s in scores:
        sum += s
    return sum / len(scores)

