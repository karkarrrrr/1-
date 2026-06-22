users = []
scores = []

def add_user():
    user =  input("학생이름을 말해주세요: ")
    users.append(user)
    score = input("학생의 점수를 알려주세요: ")
    scores.append(score)

def show_users():
    for i in range(len(users)):
        print(f"이름:{users[i]} 점수:{scores[i]}")

def scarch_user():
    scarch_user = input("검색할 이름: ")
    found = False
    for i in range(len(users)):
        if users[i] == scarch_user:
            print(f"검색결과 {users[i]}의 점수는{scores[i]}")
            found = True
            break
    if found == False:
        print("찾으시는 학생은 없습니다")

def del_users():
    del_user = input("삭제할 학생: ")
    found = False
    for i in range(len(users)):
        if users[i] == del_user:
            del users[i]
            del scores[i]
            found = True
            print(f"{del_user}삭제 완료")
            break
    if found == False:
        print("삭제할 대상이 없습니다")     

while True:
    print("\n1.학생추가 \n2.저장된 학생 목록 \n3.학생 검색 \n4.학생 삭제 \n5.종료")
    choice = input("1~5 숫자를 입력하세요: ")
    print("\n")
    
    if choice == "5":
        print("종료합니다")
        break
    
    
    if choice == "1":
            print("학생 추가")
            add_user()
    elif choice =="2":
            print("저장된 학생 목록")
            if len(users)==0:
                 print("등록된 학생이 없습니다")
                 continue
            else:
                 show_users()   
    elif choice == "3":
        print("학생 검색")
        scarch_user()
    elif choice == "4":
        print("학생 삭제")
        del_users()
    