#함수 정의
#def --> define약자
#def 함수이름(): --> 기본형태

def greet():
    print("안녕하세요.")
    print("안녕하세요.")

    #함수 안에 있는 코드를 실행하고 싶으면 함수를 "호출" 해야합니다. 함수의 이름을 부릅니다.
print("함수 호출 전")
greet() #함수 호출
print("함수 호출 후")
#함수는 여러번 호출 할ㅇ수있다
#함수에 값을 전달할 수 이쑈습ㄴ이다.
def greet_name(name): # () 안에 있는 변수명이 데이터를 전달 받는 입구 매게변수
    print(f"{name}님, 환영합니다.")

greet_name("임누림")

def show_character(name, hp, power):
    print(f"이름: {name}")
    print(f"체력: {hp}")
    print(f"공격력: {power}")
    #매개변수에 인자를 전달할떄는 순서에 맞게 꼭 전달 하ㅣㄹ것
show_character("용사", 100, 15)

def attack_message(name, damage=10):
    print(f"{name}의 공격! {damage}dmage")
attack_message("용사")
attack_message("용사", 25)

