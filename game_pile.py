import random
def Explanation_rule():
    print()
    print("*목표* 점수를 100점이상 얻어라")
    print("*규칙* 5번째 칸에 블록이 있을 시 게임 종료")
    print("'r' = 설명다시듣기")
    print("'s' = 도형 쌓기")
    print("'a' = 도형 왼쪽으로 이동")
    print("'d' = 도형 오른쪽으로 이동")
    print("'q' = 도형 왼쪽으로 돌리기")
    print("'e' = 도형 무르기")
    print("'f' = 무른 도형 사용하기")
    print()
def Print_Game_Board():
    for i_index , i in enumerate(ground):
        for j in i:
            if j == 0:
                print("□", end=(" "))
            elif j == 1:
                print("■", end=(" "))
            elif j == 2:
                print("▫", end=(" "))
            elif j == 3:
                print("=", end=(" "))
        print("|" , end=(" "))
        if i_index == 1:
            print(" 목표 점수 : 100점" , end=(" ")) 
        if i_index == 2:
            print(" 현재 점수 : " , total_score , end=(" "))
        if i_index == 3 and keep_count == 1:
            print("저장된 도형" , end=(""))
        if i_index == 4 and keep_count == 1:
            for q in keep_ground_print[0]:
                if q == 2:
                    print("□", end=(" "))
                else:
                    print("■", end=(" "))
        if i_index == 5 and keep_count == 1:
            for q in keep_ground_print[1]:
                if q == 2:
                    print("□", end=(" "))
                else:
                    print("■", end=(" "))        
        if i_index == 6 and keep_count == 1:
            for q in keep_ground_print[2]:
                if q == 2:
                    print("□", end=(" "))
                else:
                    print("■", end=(" "))  
        print()
def Ground_set():
    ground = []
    for i in range(16):
        a = []
        if i == 3:
            for _ in range(10):
                a.append(3)
            ground.append(a)
        else:
            if i <= 2:
                for _ in range(10):
                    a.append(2)
                ground.append(a)
            else:
                for _ in range(10):
                    a.append(0)
                ground.append(a)
    return ground   
def Create_Shapes():
    a = random.randint(1,4)
    Straight = [[2,2,2,2,2,2,2,2,2,2],[2,2,2,1,1,1,2,2,2,2],[2,2,2,2,2,2,2,2,2,2]]
    Triangle = [[2,2,2,2,1,2,2,2,2,2],[2,2,2,1,1,1,2,2,2,2],[2,2,2,2,2,2,2,2,2,2]]
    L =        [[2,2,2,2,1,2,2,2,2,2],[2,2,2,2,1,2,2,2,2,2],[2,2,2,1,1,2,2,2,2,2]]
    stair =    [[2,2,2,2,1,1,2,2,2,2],[2,2,2,1,1,2,2,2,2,2],[2,2,2,2,2,2,2,2,2,2]]
    if a == 1:
        ground[0:3] = Straight
        return 1
    elif a == 2:
        ground[0:3] = Triangle
        return 2
    elif a == 3:
        ground[0:3] = L
        return 3
    elif a == 4:
        ground[0:3] = stair
        return 4
def Move(direction):
    global count_move
    if direction == "l":
        if Can_Move("l"):
            count_move += 1
            lost_log = 0
            for i_index,i in enumerate(ground[0:3]):
                for j_index,j in enumerate(i):
                    if j == 1:
                        ground[i_index][j_index],ground[i_index][lost_log] = ground[i_index][lost_log],ground[i_index][j_index]
                        lost_log = j_index
                    else:
                        lost_log = j_index
        else:
            print("이동이 불가능합니다!!!")
    else:
        if Can_Move("r"):
            count_move -= 1
            for i_index,i in enumerate(ground[0:3]):
                lost_1 = 0
                lost_log = 0
                for j_index,j in enumerate(i):
                    if lost_1 == 1:
                        if j == 1:
                            ground[i_index][j_index] = 1
                            lost_1 = 1
                            continue
                        else:
                            ground[i_index][j_index] = 1
                            lost_1 = 0
                    if j == 1:
                        ground[i_index][j_index] = 2
                        lost_1 += 1
                        lost_log = j_index
                        continue
                    else:
                        lost_log = j_index
        else:
            print("이동이 불가능합니다!!!")    
def Can_Move(direction):
    if direction == "l":
        for i in ground[0:3]:
            for index,j in enumerate(i):
                if index == 0 and j == 1:
                    return False
                else:
                    continue
    else:
        for i in ground[0:3]:
            for index,j in enumerate(i):
                if index == len(i) - 1 and j == 1:
                    return False
                else:
                    continue
    return True
def Turn_left():
    global turn_count
    if turn_count == 4:
        turn_count = 0
    if now_shape == 1:
        if turn_count == 0 or turn_count == 2:
            ground[0:3] = [[2,2,2,2,1,2,2,2,2,2],[2,2,2,2,1,2,2,2,2,2],[2,2,2,2,1,2,2,2,2,2]]
            turn_count += 1
        else:
            ground[0:3] = [[2,2,2,2,2,2,2,2,2,2],[2,2,2,1,1,1,2,2,2,2],[2,2,2,2,2,2,2,2,2,2]]
            turn_count += 1
    elif now_shape == 2:
        if turn_count == 0:
            ground[0:3] = [[2,2,2,2,1,2,2,2,2,2],[2,2,2,1,1,2,2,2,2,2],[2,2,2,2,1,2,2,2,2,2]]
            turn_count += 1
        elif turn_count == 1:
            ground[0:3] = [[2,2,2,1,1,1,2,2,2,2],[2,2,2,2,1,2,2,2,2,2],[2,2,2,2,2,2,2,2,2,2]]
            turn_count += 1
        elif turn_count == 2:
            ground[0:3] = [[2,2,2,2,1,2,2,2,2,2],[2,2,2,2,1,1,2,2,2,2],[2,2,2,2,1,2,2,2,2,2]]
            turn_count += 1
        else:
            ground[0:3] = [[2,2,2,2,1,2,2,2,2,2],[2,2,2,1,1,1,2,2,2,2],[2,2,2,2,2,2,2,2,2,2]]
            turn_count += 1
    elif now_shape == 3:
        if turn_count == 0:
            ground[0:3] = [[2,2,2,1,1,1,2,2,2,2],[2,2,2,2,2,1,2,2,2,2],[2,2,2,2,2,2,2,2,2,2]]
            turn_count += 1
        elif turn_count == 1:
            ground[0:3] = [[2,2,2,2,1,1,2,2,2,2],[2,2,2,2,1,2,2,2,2,2],[2,2,2,2,1,2,2,2,2,2]]
            turn_count += 1
        elif turn_count == 2:
            ground[0:3] = [[2,2,2,1,2,2,2,2,2,2],[2,2,2,1,1,1,2,2,2,2],[2,2,2,2,2,2,2,2,2,2]]
            turn_count += 1
        else:
            ground[0:3] = [[2,2,2,2,1,2,2,2,2,2],[2,2,2,2,1,2,2,2,2,2],[2,2,2,1,1,2,2,2,2,2]]
            turn_count += 1
    else:
        if turn_count == 0 or turn_count == 2:
            ground[0:3] = [[2,2,2,2,1,2,2,2,2,2],[2,2,2,2,1,1,2,2,2,2],[2,2,2,2,2,1,2,2,2,2]]
            turn_count += 1
        else:
            ground[0:3] = [[2,2,2,2,1,1,2,2,2,2],[2,2,2,1,1,2,2,2,2,2],[2,2,2,2,2,2,2,2,2,2]]
            turn_count += 1
def find():
    index = []
    find_a = [[-1 for _ in range(10)] , [0 for _ in range(10)]]
    for i_index , i in enumerate(ground[0:3]):
        for j_index , j in enumerate(i):
            if j == 1:
                index.append(j_index)
                find_a[0][j_index] = i_index
                find_a[1][j_index] += 1
    find_a.append(list(set(index)))
    return find_a
def find_g():
    a = 0
    s = []
    intelligence , intelligence2 = find() , find()
    for i in intelligence[0]:
        if i != -1:
            if max(intelligence[0]) == i:
                a += 1
            else:
                s.append(i)
    if s == []:
        q = max(intelligence[0])
    else:
        q =  max(intelligence[0]) - min(s)
    if a > 1:
        a = True
    else:
        a = False
    for i in ground:
        for j_index in range(len(i)):
            if j_index in intelligence[2]:
                if intelligence[0][j_index] + 1 == len(ground):
                    return intelligence[0][j_index]
                elif ground[intelligence[0][j_index] + 1][j_index] == 1:
                    if a:
                        return intelligence[0][j_index]
                    else:
                        if intelligence2[0].index(max(intelligence2[0])) != j_index:
                            return intelligence[0][j_index] + q
                        else:
                            return intelligence[0][j_index] 
                else:
                    intelligence[0][j_index] += 1
def pile():
    intelligence = find()
    intelligence2 = find()
    g = find_g()
    for i in ground:
        for j_index , _ in enumerate(i):
            if j_index in intelligence[2]:
                if intelligence[0][j_index] == 0:
                    ground[g - (max(intelligence2[1]) - 1)][j_index] = 1
                if intelligence[0][j_index] > 0:
                    if intelligence[0][j_index] == 1 and intelligence[0][j_index] != max(intelligence[0]):
                        ground[g - (max(intelligence[0]) - 1)][j_index] = 1
                        while(intelligence[1][j_index] != 1):
                            ground[g - (intelligence[1][j_index])][j_index] = 1
                            intelligence[1][j_index] -= 1
                    else:
                        ground[g][j_index] = 1
                if intelligence[1][j_index] > 1:
                    while(intelligence[1][j_index] != 1):
                        ground[g - (intelligence[1][j_index] - 1)][j_index] = 1
                        intelligence[1][j_index] -= 1
def break_block():
    counter = 0
    a = []
    for i_index , i in enumerate(ground[3:]):
        if sum(i) == len(ground[0]):
            counter += 1
            a.append(i_index + 3)
    if counter != 0:
        del ground[min(a):max(a) + 1]
        for i in range(4 , counter + 4):
            ground.insert(i , [0,0,0,0,0,0,0,0,0,0])
    return 30 * (0 if counter == 0 else counter)
def game_over():
    return 1 if sum(ground[5]) else 0
def keep():
    global keep_count , keep_ground_print , keep_ground
    if keep_count != 1:
        keep_count += 1
        intillgence = find()
        for i in ground[0:3]:
            tmp = []
            for j_index , j in enumerate(i):
                if j_index in intillgence[2]:
                    tmp.append(j)
            keep_ground_print.append(tmp)
        keep_ground = ground[0:3]
    else:
        print("이미 무르기를 사용했습니다!!")
        Print_Game_Board()
        Interactions()
def Interactions():
    global now_shape,turn_count,count_move,total_score,keep_count,keep_ground_print,keep_turn_count,keep_now_shape
    print()
    order = input("키보드로 조작해주세요-->")
    if order == "r":
        Explanation_rule()
        Print_Game_Board()
        Interactions()
    elif order == "a":
        Move("l")
        Print_Game_Board()
        Interactions()
    elif order == "d":
        Move("r")
        Print_Game_Board()
        Interactions()
    elif order == "q":
        Turn_left()
        Print_Game_Board()
        Interactions()
    elif order == "s":
        pile()
        now_shape = Create_Shapes()
        turn_count = 0
        count_move = 0
        total_score += break_block()
        if game_over():
            Print_Game_Board()
            print('"패배"')
        else:
            if total_score >= 100:
                Print_Game_Board()
                print('"승리"')
            else:
                Print_Game_Board()
                Interactions()
    elif order == "e":
        keep()
        keep_turn_count = turn_count
        keep_now_shape = now_shape
        turn_count = 0
        count_move = 0
        now_shape = Create_Shapes()
        Print_Game_Board()
        Interactions()
    elif order == "f":
        if keep_count == 1:
            ground[0:3] = keep_ground
            keep_count = 0
            turn_count = keep_turn_count
            now_shape = keep_now_shape
            keep_ground_print = []
            Print_Game_Board()
            Interactions()
        else:
            print("저장하지않고 불러올 수 없습니다!!")
            Print_Game_Board()
            Interactions()
keep_turn_count , keep_now_shape , keep_count , total_score , turn_count , count_move = 0 , 0 , 0 , 0 , 0 , 0
keep_ground , ground , keep_ground_print= [] , [] , []
Explanation_rule()
ground = Ground_set()
now_shape = Create_Shapes()
Print_Game_Board()
Interactions()