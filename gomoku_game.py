import random

class Gomoku:
    def __init__(self):
        self.size = 10
        self.board = [['.' for _ in range(self.size)] for _ in range(self.size)]
        self.last_move = None
    
    def print_board(self):
        print('\n   ', end='')
        for i in range(self.size):
            print(f'{i} ', end='')
        print()
        
        for i in range(self.size):
            print(f'{i}  ', end='')
            for j in range(self.size):
                print(f'{self.board[i][j]} ', end='')
            print()
        print()
    
    def is_valid_move(self, row, col):
        return 0 <= row < self.size and 0 <= col < self.size and self.board[row][col] == '.'
    
    def make_move(self, row, col, player):
        if self.is_valid_move(row, col):
            self.board[row][col] = player
            self.last_move = (row, col)
            return True
        return False
    
    def check_winner(self, row, col, player):
        directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
        
        for dr, dc in directions:
            count = 1
            
            # 向前檢查
            r, c = row + dr, col + dc
            while 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == player:
                count += 1
                r += dr
                c += dc
            
            # 向後檢查
            r, c = row - dr, col - dc
            while 0 <= r < self.size and 0 <= c < self.size and self.board[r][c] == player:
                count += 1
                r -= dr
                c -= dc
            
            if count >= 5:
                return True
        
        return False
    
    def get_ai_move(self):
        candidates = []
        
        # 找所有相鄰已有棋子的空位
        for i in range(self.size):
            for j in range(self.size):
                if self.board[i][j] == '.':
                    for di in [-1, 0, 1]:
                        for dj in [-1, 0, 1]:
                            ni, nj = i + di, j + dj
                            if 0 <= ni < self.size and 0 <= nj < self.size and self.board[ni][nj] != '.':
                                candidates.append((i, j))
                                break
        
        if candidates:
            return random.choice(candidates)
        else:
            # 第一步在中心附近
            center = self.size // 2
            for i in range(center - 2, center + 3):
                for j in range(center - 2, center + 3):
                    if self.is_valid_move(i, j):
                        return (i, j)

def play():
    print("=" * 30)
    print("  歡迎玩五子棋 (10×10)！")
    print("=" * 30)
    print("你是 O，電腦是 X")
    print("輸入行 列 來下棋 (例：5 5)")
    print("=" * 30)
    
    game = Gomoku()
    game.print_board()
    
    while True:
        # 玩家走步
        while True:
            try:
                user_input = input("你的位置 (行 列)：").strip()
                if not user_input:
                    continue
                row, col = map(int, user_input.split())
                if game.is_valid_move(row, col):
                    game.make_move(row, col, 'O')
                    break
                else:
                    print("❌ 位置已被占用或超出棋盤！")
            except:
                print("❌ 請輸入有效的位置 (例：5 5)")
        
        game.print_board()
        
        if game.check_winner(game.last_move[0], game.last_move[1], 'O'):
            print("🎉 恭喜！你贏了！")
            break
        
        # 電腦走步
        row, col = game.get_ai_move()
        game.make_move(row, col, 'X')
        print(f"💻 電腦下在 ({row}, {col})")
        game.print_board()
        
        if game.check_winner(row, col, 'X'):
            print("😔 電腦贏了！")
            break

if __name__ == '__main__':
    while True:
        play()
        again = input("\n再玩一局？(y/n)：").strip().lower()
        if again != 'y':
            print("謝謝遊玩！")
            break
