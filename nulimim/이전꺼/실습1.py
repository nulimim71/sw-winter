from os import remove
from random import choice

items = ["검", "방패", "물약"]

while True:
    print("\n=== 아이템 가방 ===\n", "1. 목록 보기\n","2. 아이템 추가\n", "3. 아이템 버리기\n" , "0. 종료\n" )

    menu = input(" 메뉴 선택:")

    if menu == "0":
        print("가방을 닫습니다.")
        break

    elif menu == "1":
        if len(items) == 0:
            print("가방이 비어있다.")
        else:
            for index, items in enumerate(items, start=1):
                print(f"{index}, {items}")
        pass
    elif menu == "2":
        name = input("추가할 아이템: ").strip()
        if not name:
            print("비어있는 이름입니다.")
        else:
            items.remove(name)
            print(f"'{name}'이 추가됨")
        pass

    elif menu == "3":
        name = input("버릴 아이템:").strip()
        if name in items:
            items.remove(name)
            print(f"'{name}'을 버렸다.")

        else:
            print("비어있다.")
        pass

    else:
        print("잘못된 입력입니다.")

#=========================================================================
items = ["검", "물약"]

while True:
    print("\n=== 아이템 가방 ===")
    print("1. 목록 보기")
    print("2. 아이템 추가")
    print("3. 아이템 버리기")
    print("4.아이템버려")
    print("0. 종료")

    menu = input("메뉴 선택: ")

    if menu == "0":
        print("가방을 닫습니다.")
        break

    elif menu == "1":
       print("현재 가방")

       if len(items) == 0:
           print("bag is ety")

       else:
           for number, item in enumerate(items, start=1):
               print(f"{number}.{item}")



    elif menu == "2":

        if len(items) >= 5:
            print("bag is full.")
            continue

        name = input("추가할 아이템: ")

        if name == "":
            print("추가할 아이템:")
        else:
            items.append(name)
            print(f"{name} 획득!")

    elif menu == "3":

        for number, item in enumerate(items, start=1)
            print(f"{number}. {item}")

        choice = int(input("remove item number:"))

        if 0 <= choice

       """if name in items:
            items.remove(name)
            print(f"{name}을 remove")
        else:
            print("해당 아이템이 없습니다.")
            """
    elif menu == "4":
        if len(items) == 0:
            print("버릴 아이템이 업습ㄴㅣ다.")

        else:
            removed = items.pop()
            print(f"last item{removed} remove")
    elif menu == "5":
        name = input("찾을 아이템:")

        if name == "":
            print("plz write the item name.")
            continue

        if name in items:
            print(f"{}")
        else:
            print(f"{}")


    else:
        print("잘못된 메뉴입니다.")
#=====================================================================================
