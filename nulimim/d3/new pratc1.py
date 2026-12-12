player = {
    "name" : "용사",
    "level" : 1,
    "hp" : 20,
    "power" : 15
}
print(player)

player["hp"] -= 25
if player["hp"] < 0:
    player["hp"] = 0
print("===== hp 차감 후 =====")
print(player)

player["defense"] = 5
print("===== 방어력 추가 후 =====")
print(player)


print("===== mp 유무 확인 =====")
print(player.get("mp", 0))

if "power" in player:
    player["power"] += 10
print("===== 공격력 추가 후 =====")
print(player)

player["potion"] = 1
if player.get("potion", 0) > 0 :
    player["potion"] -= 1
    print("물약을 사용 했습니다. 남은 수량: ", player["potion"])
else:
    print("사용할 물약이 없습니다.")

# 강의 자료 4일차 5-8. 딕셔너리 실습
