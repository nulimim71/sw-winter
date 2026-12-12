from random import sample

heros = [
    {"name":"용사", "hp" : 100, "power" : 15},
    {"name": "마법사", "hp": 70, "power": 25},
    {"name": "궁수", "hp": 85, "power": 17}
]

#강의자료 4일차이ㅢ 6-4 캐릭터 목록 실습
for h in heros:
    print(h["name"])

for h in heros:
    if h["hp"] >= 80:
        print(h["name"])
count = 0
for h in heros:
    if h ["power"] >= 20:
        count += 1
print(count)

for h in heros:
    if h["hp"] == 0:
        continue
    print(h)

strongest = heros[0]

for h in heros:
    if h["power"] > strongest["power"]:
        strongest = h

    print(strongest)

    sample = {
        "name" : "임누림",
        "age" : 16
    }

    def sample_def(sample_dict):
 """sample_dict 자리에 어떠한 딕셔너리가 들어온다."""
    print(sample_def["name"])

    def make_dict(name, age):
        dict={}
        dict["name"] = name
        dict["age"] = age
        return dict

    sample_def(sample)
    new_dict = make_dict("임누림", 16)
    print(new_dict)