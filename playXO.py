def print_board(board):
    """Печатает игровое поле в консоли."""
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 9)
    print("\n")

def check_winner(board, player):
    """Проверяет, выиграл ли игрок."""
    # Проверка строк
    for row in board:
        if all([cell == player for cell in row]):
            return True
    # Проверка столбцов
    for col in range(3):
        if all([board[row][col] == player for row in range(3)]):
            return True
    # Проверка диагоналей
    if all([board[i][i] == player for i in range(3)]) or \
       all([board[i][2-i] == player for i in range(3)]):
        return True
    return False

def is_board_full(board):
    """Проверяет, заполнено ли поле (ничья)."""
    for row in board:
        if " " in row:
            return False
    return True

def get_move(player):
    """Запрашивает у игрока номер клетки для хода."""
    while True:
        try:
            move = int(input(f"Игрок {player}, введите номер клетки (1-9): "))
            if 1 <= move <= 9:
                return move
            else:
                print("Число должно быть от 1 до 9!")
        except ValueError:
            print("Введите целое число!")

def play_game():
    """Основная функция игры."""
    # Инициализация поля
    board = [[" " for _ in range(3)] for _ in range(3)]
    # Соответствие номера клетки координатам
    cell_to_coord = {
        1: (0, 0), 2: (0, 1), 3: (0, 2),
        4: (1, 0), 5: (1, 1), 6: (1, 2),
        7: (2, 0), 8: (2, 1), 9: (2, 2)
    }
    current_player = "X"
    moves_count = 0

    print("Добро пожаловать в игру 'Крестики-нолики'!")
    print("Номера клеток:")
    print(" 1 | 2 | 3 ")
    print("-----------")
    print(" 4 | 5 | 6 ")
    print("-----------")
    print(" 7 | 8 | 9 \n")

    while True:
        print_board(board)
        move = get_move(current_player)
        row, col = cell_to_coord[move]

        if board[row][col] != " ":
            print("Эта клетка уже занята! Выберите другую.")
            continue

        # Делаем ход
        board[row][col] = current_player
        moves_count += 1

        # Проверка победы
        if check_winner(board, current_player):
            print_board(board)
            print(f"🎉 Игрок {current_player} победил! Поздравляем!")
            break

        # Проверка ничьей
        if moves_count == 9:
            print_board(board)
            print("🤝 Ничья! Поле полностью заполнено.")
            break

        # Смена игрока
        current_player = "O" if current_player == "X" else "X"

if __name__ == "__main__":
    play_game()