from datetime import datetime
# список для хранения счёта,0  элемент - очки пользователя, 1й - компьютера
score = [0,0]

def changeScore(n):
    score[n-1] = score[n-1] +1
    return

def showScore():
    return f'Пользователь {score[0]} - Компьютер {score[1]}'

def saveResults():
    file = open('results.txt','w')
    now = datetime.now()
    str = f' Счёт игры от {now} : \n {showScore()} \n'
    file.write(str)
    return    