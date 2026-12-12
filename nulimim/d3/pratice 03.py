#딕셔너리;도 반복문과 단짝
hero = {"name": "용사", "hp": 100, "power": 15}

# 3개의 명령어
# 키 모록을 불러오는 keys()
# 값(value) 목록을 불러오는 values()
# 키와 값 모두를 불러오는 items()
print(hero.keys())
print(hero.items())
print(hero.values())

#key만 꺼내기
for key in hero.keys():
    print(key, hero[key])

for value in hero.values():
    print(value)

for key, value in hero.items():
    print(key)
    print(value)
    print()

#리스트 + 딕셔너리
# 리스트는 데이터를 여러개를 가질수 있다.
 #리스트에 들어기는 각각의 데이터로 딕셔너리를 넣는다면?
heros = [
    {"name":"용사", "hp" : 100, "power" : 15},
    {"name": "마법사", "hp": 70, "power": 25},
    {"name": "궁수", "hp": 85, "power": 17}
]
#리스트 --> 첫 번째 데이터를 꺼낼려면?
print("===== 리스트 + 딕셔너리 =====")
print(heros[0] ["hp"])  # -->    {"name":"용사", "hp" : 100, "power" : 15},
print(heros[1] ["name"]) #-->     {"name": "마법사", "hp": 70, "power": 25},

print("===== 반복문 사용 =====")
for h in heros:
    print(h["name"]) #h는 무엇인가.
