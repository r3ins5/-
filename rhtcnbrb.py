def print_board(board):
    """Функция для отображения текущего состояния игрового поля."""
    print("\n".join([" | ".join(row) for row in board]))
    print()

def check_winner(board):
    """Функция для проверки завершенности игры (победитель или ничья)."""
    # Проверить строки нада
    for row in board:
        if row[0] == row[1] == row[2] != " ":
            return row[0]  # Возвращает 'X' или 'O'

    # столбцы
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] != " ":
            return board[0][col]

    #  диагонали
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]

    # ничья
    if all(cell != " " for row in board for cell in row):
        return "Ничья"

    return None  # ещё играем

def is_valid_move(board, row, col):
    """Функция для проверки корректности ввода пользователем координат для хода."""
    return 0 <= row < 3 and 0 <= col < 3 and board[row][col] == " "

def main():
    """Основная функция игры."""
    board = [[" " for _ in range(3)] for _ in range(3)]  # Создать поле
    current_player = "X"

    while True:
        print_board(board)  # Отображение
        print(f"Игрок {current_player}, ваш ход. Введите координаты (строка и столбец) через пробел:")

        try:
            row, col = map(int, input().strip().split())
        except ValueError:
            print("Некорректный ввод. Попробуйте еще раз.")
            continue

        if is_valid_move(board, row, col):
            board[row][col] = current_player  # Выполнение хода
            winner = check_winner(board)  # Проверка на победителя или лузера

            if winner:
                print_board(board)
                if winner == "Ничья":
                    print("Игра завершилась ничьей!")
                else:
                    print(f"Игрок {winner} выиграл!")
                break  # Завершить игру
            # Смена игрока
            current_player = "O" if current_player == "X" else "X"
        else:
            print("Неверный ход. Попробуйте еще раз.")

# Запустить игру
if __name__ == "__main__":
    main()


