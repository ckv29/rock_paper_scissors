import random
import sys
import ScoreBoard

dialog_dickt = {
    'intro' : 'Добро пожаловать в игру! Сейчас мы на каменцы определим, кто круче.',
    'rules' : 'Когда ход перейдёт к Вам введите один из трёх вариантов: 1) stone 2) paper 3) scissors. Если надоело играть - введите exit ',
    'move_pl' : 'Ваш ход: ',
    'draw' : 'Ничья!',
    'plWin' : 'Поздравляю! Вы выиграли!',
    'cpuWin' : 'Увы, вам не повезло, победа в этом раунде осталась за мной.',
    'tryAgain' : 'Если продолжаем играть введите yes: ',
    'exit' : 'До свидания!',
    'notValidMove' : 'Нет такого хода, попробуйте ещё раз!',
    'writeScore' : 'Если хотите записать счёт игры введите yes: '
}

items = ['stone','paper','scissors']


# Ход компьютера
def cpu_move():
    return random.choice(items)


### Ход игрока
def plyer_move():
    move = input(dialog_dickt['move_pl'])    
    return move


# Функция определения победителя
def who_win(plMove,cpuMove):
    if plMove == cpuMove:
        res='draw'
    elif (plMove == 'stone' and cpuMove == 'scissors') or (plMove == 'paper' and cpuMove == 'stone') or (plMove == 'scissors' and cpuMove == 'paper'):
        res='plWin'
        ScoreBoard.changeScore(1)
    else:
        res='cpuWin'    
        ScoreBoard.changeScore(2)
    return res            


def main():
    # Приветствие
    print(dialog_dickt['intro'])
    print(dialog_dickt['rules'])
    
    # Игровой цикл
    while True:
        plMove=''
        # Цикл хода пользователя
        while plMove == '':
            plMove = plyer_move()
            if plMove == 'exit':
                print(dialog_dickt['exit'])
                sys.exit(0)
            # Проверка хода на валидность    
            if plMove not in items:
                print(dialog_dickt['notValidMove'])
                print(dialog_dickt['rules'])
                plMove=''

        cpuMove = cpu_move()
        print(f'Мой ход: {cpuMove}')
        res = who_win(plMove, cpuMove)
        print(dialog_dickt[res])
        print(f'Счёт : \n {ScoreBoard.showScore()}')
        # Запись в файл       
        if input(dialog_dickt['writeScore']) == 'yes':
            ScoreBoard.saveResults()
        if input(dialog_dickt['tryAgain']) != 'yes':
            print(dialog_dickt['exit'])
            sys.exit(0)
    
    return

main()
