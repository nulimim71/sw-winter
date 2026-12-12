#딕셔너리
# 각각의 데이터마다 의미를 부여합니다.
# 의미는 '키'
# 그 키가 가지고 있는 데이터 '값(value)

# "키와 값(value)로 이루어진 데이터 타입 딕셔너리"
hero = {
    "name" : "김용사",
    "hp" : 100,
    "power" : 15
} #딕셔너리 선언
# :콜론을 기준으로 좌측에 작성된것이 key
# 우측에 작성된 것이 value

print(hero["name"])
print(hero["power"])

#딕셔너리의 값 수정하는 방법
print("변경 전:", hero)
hero["name"] = "박용사"

#hp를 10만큼 차감
hero["hp"] = hero["hp"] - 10
#공격력을 20만큼 증가
hero["power"] += 20

print("변경 후:", hero)

#키 목록: name, hp, power
# 키를 추가하고 싶다면?
# 그냥 없어도 있는 것 처럼 키를 작성하면 됩니다.
# level이라는 키는 없습니다.
print("변경전: ", hero)

hero["level"] = 1 #없는 키에 대해 수정을 시도하면 키가 추가

print("변경후: ", hero)
#하지만 없는 키를 조회하려고 하면 에러가 납니다.
# print(hero["sample"])

#개발 하다보면 없는 키에 대해서 조회하는 순간이 있습니다.
# 에러 발생시키고 코드 진행이 안될 순 없음..
# get() 안전하게 키에 대해서 조회를 시도함

print("===== get으로 조회 =====")
print(hero.get("name:")) #hero["name"]
print(hero.get("sample")) #None 없는데요? 에러는 아닙니다.
print(hero.get("sample", 0)) #sample 키가 없는경우 0으로 출력해라

#해당하는 키가 있냐 없냐? 명령어
# in
#hero에 name이라는 키가 있는가?
print("hp" in hero)
print("sample" in hero)
print("변경전: ", hero)

if "level" in hero:
    hero["level"] += 1

print("변경후: ", hero)

#딕셔너리 키 삭제
# del
# power에 해당하는 항목 삭제
print("변경 전:", hero)

del hero["power"]

print("변경 후:", hero)
#