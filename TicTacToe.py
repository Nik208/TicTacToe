import os
import random

folder = "/Users/User/Desktop/Лекции_МПТ/ОАИП/А.А Никонова (Python)/Практические/ПР3/TicTacToeDATA"

if os.path.isdir(folder):
    None
else:
    os.mkdir('/Users/User/Desktop/Лекции_МПТ/ОАИП/А.А Никонова (Python)/Практические/ПР3/TicTacToeDATA')
    file_path = os.path.join(folder, "DATA.txt")
    with open(file_path, "w", encoding="utf-8") as file:
        file.write("X=0\n" )
        file.write("O=0\n")
        file.write("Draw=0\n")
        file.write("Bot=0\n")
        file.write("Player=0\n")

DATA_file = "DATA.txt"

def DATA_transfer(file_path):
    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as file:
            file.write("X=0\n" )
            file.write("O=0\n")
            file.write("Draw=0\n")
            file.write("Bot=0\n")
            file.write("Player = 0\n")
    stats = {"X": 0, "O": 0, "Draw": 0, "Bot": 0, "Player": 0}
    with open (file_path, 'r', encoding='utf-8') as file:
        for line in file:
            if "=" in line:
                key, val = line.strip().split("=")
                stats[key] = int(val)
    return stats
def DATA_Save(stats, file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        for key, value in stats.items():
            file.write(f"{key}={value}\n")
def DATA_Update(Winner, file_path):
    stats = DATA_transfer(file_path)

    if Winner == "X":
        stats["X"] += 1
    elif Winner == "O":
        stats["O"] += 1
    elif Winner == "Draw":
        stats["Draw"] += 1
    elif Winner == "Bot":
        stats["Bot"] += 1
    elif Winner == "Player":
        stats["Player"] += 1


    DATA_Save(stats, file_path)

    

Spots = ["1", "2" ,"3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "15", "16", "17", "18", "19", "20", "21", "22", "23", "24", "25"]
Board = ""
WinCheck = 0
Leave = False


def PrintBoard(BoardType, Spots):
    if BoardType == 3:
        PrintBoard3(Spots)
    elif BoardType == 4:
        PrintBoard4(Spots)
    elif BoardType == 5:
        PrintBoard5(Spots)
    else:
        print("Ошибка")
def PrintBoard3(Spots):
    print(f"{Spots[0]} | {Spots[1]} | {Spots[2]}")
    print("----------")
    print(f"{Spots[3]} | {Spots[4]} | {Spots[5]}")
    print("----------")
    print(f"{Spots[6]} | {Spots[7]} | {Spots[8]}")
def PrintBoard4(Spots):
    print(f"{Spots[0]}  | {Spots[1]}  | {Spots[2]}  | {Spots[3]}")
    print("------------------")
    print(f"{Spots[4]}  | {Spots[5]}  | {Spots[6]}  | {Spots[7]}")
    print("------------------")
    print(f"{Spots[8]}  | {Spots[9]} | {Spots[10]} | {Spots[11]}")
    print("------------------")
    print(f"{Spots[12]} | {Spots[13]} | {Spots[14]} | {Spots[15]}")
def PrintBoard5(Spots):
    print(f"{Spots[0]}  | {Spots[1]}  | {Spots[2]}  | {Spots[3]}  | {Spots[4]}")
    print("-----------------------")
    print(f"{Spots[5]}  | {Spots[6]}  | {Spots[7]}  | {Spots[8]}  | {Spots[9]}")
    print("-----------------------")
    print(f"{Spots[10]} | {Spots[11]} | {Spots[12]} | {Spots[13]} | {Spots[14]}")
    print("-----------------------")
    print(f"{Spots[15]} | {Spots[16]} | {Spots[17]} | {Spots[18]} | {Spots[19]}")
    print("-----------------------")
    print(f"{Spots[20]} | {Spots[21]} | {Spots[22]} | {Spots[23]} | {Spots[24]}")
def boardcheck():
    while True:
        try:
            print("Введите Размер поля (3-5)")
            BoardType = int(input())
            if not (2 < BoardType < 6):
                print("Невалидный ввод")
            else:
                return BoardType
        except ValueError:
            print("невалидный ввод")
def PlayerTurnX(Spots, BoardRange, BoardType):
    print("Ваш ход X!")
    while True:
        try:
            print(f"Выберите клетку для хода {BoardRange}:")
            TurnC = input()
            Check = int(TurnC)
            AcTurn = int(TurnC) - 1
            if (BoardType == 3 and not (0 < Check < 10)) or (BoardType == 4 and not (0 < Check < 17)) or (BoardType == 5 and not (0 < Check < 26)):
                print("Ошибка, число вне диапазона")
            else:
                    if Spots[AcTurn] == TurnC:
                        Spots[AcTurn] = "X"
                        return Spots
                    elif Spots[AcTurn] == "X" or Spots[AcTurn] == "O":
                        print("Клетка уже занята")
        except ValueError:
            print("Ошибак ввода")
def PlayerTurnO(Spots, BoardRange, BoardType):
    print("Ваш ход O!")
    while True:
        try:
            print(f"Выберите клетку для хода {BoardRange}:")
            TurnC = input()
            Check = int(TurnC)
            AcTurn = int(TurnC) - 1
            if (BoardType == 3 and not (0 < Check < 10)) or (BoardType == 4 and not (0 < Check < 17)) or (BoardType == 5 and not (0 < Check < 26)):
                print("Ошибка, число вне диапазона")
            else:
                    if Spots[AcTurn] == TurnC:
                        Spots[AcTurn] = "O"
                        return Spots
                    elif Spots[AcTurn] == "X" or Spots[AcTurn] == "O":
                        print("Клетка уже занята")
        except ValueError:
            print("Ошибак ввода")
def WinSequenceChecck(Spots, BoardType):
    if BoardType == 3:
        winSequence = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
                       (0, 3, 6), (1, 4, 7), (2, 5, 8),
                       (0, 4, 8), (2, 4, 6)]
        for a, b, c in winSequence:
            if Spots[a] == Spots[b] == Spots[c] == "X":
                print("X - Победили!")
                return 1
            elif Spots[a] == Spots[b] == Spots[c] == "O":
                print("O - Победили!")
                return 2
        return 0
    elif BoardType == 4:
        winSequence = [(0, 1, 2, 3), (4, 5, 6, 7), (8, 9, 10, 11), (12, 13, 14, 15),
                       (0, 4, 8, 12), (1, 5, 9, 13), (2, 6, 10, 14), (3, 7, 11, 15),
                       (0, 5, 10, 15), (12, 9, 6, 3)]
        for a, b, c, d in winSequence:
            if Spots[a] == Spots[b] == Spots[c] == Spots[d] == "X":
                print("X - Победили!")
                return 1
            elif Spots[a] == Spots[b] == Spots[c] == Spots[d] == "O":
                print("O - Победили!")
                return 2
        return 0
    elif BoardType == 5:
        winSequence = [(0, 1, 2, 3, 4), (5, 6, 7, 8, 9), (10, 11, 12, 13, 14), (15, 16, 17, 18, 19), (20, 21, 22, 23, 24),
                       (0, 5, 10, 15, 20), (1, 6, 11, 16, 21,), (2, 7, 12, 17, 22), (3, 8, 13, 18, 23), (4, 9, 14, 19, 24),
                       (0, 6, 12, 18, 24), (20, 16, 12, 8, 4)]
        for a, b, c, d, e in winSequence:
            if Spots[a] == Spots[b] == Spots[c] == Spots[d] == Spots[e] == "X":
                print("X - Победили!")
                return 1
            elif Spots[a] == Spots[b] == Spots[c] == Spots[d] == Spots[e] == "O":
                print("O - Победили!")
                return 2
        return 0
def SoftLockCheck(Spots, BoardType):
    SoftlockCount = 0
    if BoardType == 3:
        for i in Spots:
            if i == "X" or i == "O":
                SoftlockCount += 1
        if SoftlockCount == 9:
            return 1
        else:
            return 0
    elif BoardType == 4:
        for i in Spots:
            if i == "X" or i == "O":
                SoftlockCount += 1
        if SoftlockCount == 16:
            return 1
        else:
            return 0
    elif BoardType == 5:
        for i in Spots:
            if i == "X" or i == "O":
                SoftlockCount += 1
        if SoftlockCount == 25:
            return 1
        else:
            return 0
def BotPlay(Spots, BoardType):
    print("Ход робота")
    TurnNotDone = True
    Turn = 0
    if BoardType == 3:
        while TurnNotDone == True:
            Turn = random.randint(1,8)
            if Spots[Turn] == "X" or Spots[Turn] == "O":
                None
            else:
                Spots[Turn] = "O"
                TurnNotDone = False
    elif BoardType == 4:
        while TurnNotDone == True:
            Turn = random.randint(1,15)
            if Spots[Turn] == "X" or Spots[Turn] == "O":
                None
            else:
                Spots[Turn] = "O"
                TurnNotDone = False
    elif BoardType == 5:
        while TurnNotDone == True:
            Turn = random.randint(1,24)
            if Spots[Turn] == "X" or Spots[Turn] == "O":
                None
            else:
                Spots[Turn] = "O"
                TurnNotDone = False


print("Добро пожаловать в Крестики-Нолики!")
print("Выберите тип игры: 1. Два игрока / 2. Против робота")
print("Введите числом:")
while True:
    try:
        GameType = int(input())
        if GameType == 1:
            while Leave == False:
                FirstTurn = random.randint(0,2)
                BoardType = boardcheck()
                if BoardType == 3:
                    BoardRange = "(1/9)"
                elif BoardType == 4:
                    BoardRange = "(1/16)"
                elif BoardType == 5:
                    BoardRange = "(1/25)"
                PrintBoard(BoardType, Spots)
                if FirstTurn == 0:
                    while WinCheck == 0:
                        if WinCheck == 0:
                            SoftLock = SoftLockCheck(Spots, BoardType)
                            if SoftLock == 0:
                                PlayerTurnX(Spots, BoardRange, BoardType)
                                PrintBoard(BoardType, Spots)
                                WinCheck = WinSequenceChecck(Spots, BoardType)
                            else:
                                print("Ничья!")
                                break
                        if WinCheck == 0:
                            SoftLock = SoftLockCheck(Spots, BoardType)
                            if SoftLock == 0:
                                PlayerTurnO(Spots, BoardRange, BoardType)
                                PrintBoard(BoardType, Spots)
                                WinCheck = WinSequenceChecck(Spots, BoardType)
                            else:
                                print("Ничья!")
                                break
                    file_path = os.path.join(folder, "DATA.txt")
                    if WinCheck == 1:
                        DATA_Update("X", file_path)
                    elif WinCheck == 2:
                        DATA_Update("O", file_path)
                    elif SoftLock == 1:
                        DATA_Update("Draw", file_path)

                if FirstTurn == 1:
                    while WinCheck == 0:
                        if WinCheck == 0:
                            SoftLock = SoftLockCheck(Spots, BoardType)
                            if SoftLock == 0:
                                PlayerTurnO(Spots, BoardRange, BoardType)
                                PrintBoard(BoardType, Spots)
                                WinCheck = WinSequenceChecck(Spots, BoardType)
                            else:
                                print("Ничья!")
                                break
                        if WinCheck == 0:
                            SoftLock = SoftLockCheck(Spots, BoardType)
                            if SoftLock == 0:
                                PlayerTurnX(Spots, BoardRange, BoardType)
                                PrintBoard(BoardType, Spots)
                                WinCheck = WinSequenceChecck(Spots, BoardType)
                            else:
                                print("Ничья!")
                                break
                    file_path = os.path.join(folder, "DATA.txt")
                    if WinCheck == 1:
                        DATA_Update("X", file_path)
                    elif WinCheck == 2:
                        DATA_Update("O", file_path)
                    elif SoftLock == 1:
                        DATA_Update("Draw")
                print("Ещё однк игру? (Да/Нет)" , file_path)
                while True:
                    LeaveCheck = input()
                    if LeaveCheck == "да":
                        print("")
                        break
                    elif LeaveCheck == "нет":
                        Leave = True
                        break
                    else:
                        print("Невалидный ввод, попробуйте ещё раз")
            break
        if GameType == 2:
            while Leave == False:
                FirstTurn = random.randint(0,1)
                BoardType = boardcheck()
                if BoardType == 3:
                    BoardRange = "(1/9)"
                elif BoardType == 4:
                    BoardRange = "(1/16)"
                elif BoardType == 5:
                    BoardRange = "(1/25)"
                PrintBoard(BoardType, Spots)
                if FirstTurn == 0:
                    while WinCheck == 0:
                        if WinCheck == 0:
                            SoftLock = SoftLockCheck(Spots, BoardType)
                            if SoftLock == 0:
                                PlayerTurnX(Spots, BoardRange, BoardType)
                                PrintBoard(BoardType, Spots)
                                WinCheck = WinSequenceChecck(Spots, BoardType)
                            else:
                                print("Ничья!")
                                break
                        if WinCheck == 0:
                            SoftLock = SoftLockCheck(Spots, BoardType)
                            if SoftLock == 0:
                                BotPlay(Spots, BoardType)
                                PrintBoard(BoardType, Spots)
                                WinCheck = WinSequenceChecck(Spots, BoardType)
                            else:
                                print("Ничья!")
                                break
                    file_path = os.path.join(folder, "DATA.txt")
                    if WinCheck == 1:
                        DATA_Update("Player", file_path)
                    elif WinCheck == 2:
                        DATA_Update("Bot", file_path)
                    elif SoftLock == 1:
                        DATA_Update("Draw", file_path)
                if FirstTurn == 1:
                    while WinCheck == 0:
                        if WinCheck == 0:
                            SoftLock = SoftLockCheck(Spots, BoardType)
                            if SoftLock == 0:
                                BotPlay(Spots, BoardType)
                                PrintBoard(BoardType, Spots)
                                WinCheck = WinSequenceChecck(Spots, BoardType)
                            else:
                                print("Ничья!")
                                break
                        if WinCheck == 0:
                            SoftLock = SoftLockCheck(Spots, BoardType)
                            if SoftLock == 0:
                                PlayerTurnX(Spots, BoardRange, BoardType)
                                PrintBoard(BoardType, Spots)
                                WinCheck = WinSequenceChecck(Spots, BoardType)
                            else:
                                print("Ничья!")
                                break
                    file_path = os.path.join(folder, "DATA.txt")
                    if WinCheck == 1:
                        DATA_Update("Player", file_path)
                    elif WinCheck == 2:
                        DATA_Update("Bot", file_path)
                    elif SoftLock == 1:
                        DATA_Update("Draw", file_path)
                print("Ещё однк игру? (Да/Нет)")
                while True:
                    LeaveCheck = input()
                    if LeaveCheck == "да":
                        print("")
                        break
                    elif LeaveCheck == "нет":
                        Leave = True
                        break
                    else:
                        print("Невалидный ввод, попробуйте ещё раз")
            break
    except ValueError:
        print("Не валидный ввод")

