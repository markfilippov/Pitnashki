import tkinter as tk
import random


class Puzzle15:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Пятнашки")
        self.root.configure(bg='#8B6914')
        self.tiles = list(range(1, 16)) + [0]
        self.empty = 15
        self.buttons = []
        self.game_over = False
        self.create_widgets()
        self.shuffle()
        self.root.mainloop()

    def create_widgets(self):
        frame = tk.Frame(self.root, bg='#5C3A1E', relief='ridge', bd=10)
        frame.grid(row=0, column=0, padx=20, pady=20)

        wood_colors = ['#D2A679', '#C4956A', '#B8865A', '#A8784A',
                       '#DEB887', '#D2A679', '#C4956A', '#B8865A',
                       '#E8C99B', '#DEB887', '#D2A679', '#C4956A',
                       '#F0D5B0', '#E8C99B', '#DEB887', '#D2A679']

        for i in range(4):
            row = []
            for j in range(4):
                idx = i * 4 + j
                btn = tk.Button(frame, width=6, height=3, font=('Arial', 18, 'bold'),
                                relief='raised', bd=3,
                                bg=wood_colors[idx],
                                activebackground=wood_colors[idx],
                                command=lambda r=i, c=j: self.move(r, c))
                btn.grid(row=i, column=j, padx=3, pady=3)
                row.append(btn)
            self.buttons.append(row)

        self.status = tk.Label(self.root, text="", font=('Arial', 16, 'bold'),
                               bg='#8B6914', fg='#F5DEB3')
        self.status.grid(row=1, column=0, pady=10)

        self.reset_btn = tk.Button(self.root, text="🌳 Начать заново", font=('Arial', 14, 'bold'),
                                   bg='#5C3A1E', fg='#F5DEB3', relief='raised', bd=4,
                                   activebackground='#4A2E18',
                                   command=self.reset)
        self.reset_btn.grid(row=2, column=0, pady=10)

        self.update_display()

    def update_display(self):
        wood_colors = ['#D2A679', '#C4956A', '#B8865A', '#A8784A',
                       '#DEB887', '#D2A679', '#C4956A', '#B8865A',
                       '#E8C99B', '#DEB887', '#D2A679', '#C4956A',
                       '#F0D5B0', '#E8C99B', '#DEB887', '#D2A679']

        for i in range(4):
            for j in range(4):
                idx = i * 4 + j
                val = self.tiles[idx]
                if val != 0:
                    self.buttons[i][j].config(text=str(val), bg=wood_colors[idx],
                                              fg='#3E1F0D')
                else:
                    self.buttons[i][j].config(text='', bg='#4A2E18',
                                              relief='sunken')

    def check_win(self):
        if self.tiles == list(range(1, 16)) + [0]:
            self.game_over = True
            self.status.config(text="🌲 Победа! 🌲", fg="#FFD700")
            return True
        return False

    def move(self, i, j):
        if self.game_over:
            return
        idx = i * 4 + j
        if self.empty not in [idx - 1, idx + 1, idx - 4, idx + 4]:
            return
        if idx == self.empty:
            return
        if abs(idx - self.empty) == 4 or (abs(idx - self.empty) == 1 and idx // 4 == self.empty // 4):
            self.tiles[self.empty], self.tiles[idx] = self.tiles[idx], self.tiles[self.empty]
            self.empty = idx
            self.update_display()
            if self.check_win():
                self.update_display()

    def shuffle(self):
        for _ in range(1000):
            neighbors = [self.empty - 1, self.empty + 1, self.empty - 4, self.empty + 4]
            valid = [n for n in neighbors if 0 <= n < 16 and (abs(n - self.empty) != 1 or n // 4 == self.empty // 4)]
            if valid:
                n = random.choice(valid)
                self.tiles[self.empty], self.tiles[n] = self.tiles[n], self.tiles[self.empty]
                self.empty = n
        self.update_display()
        self.game_over = False
        self.status.config(text="")

    def reset(self):
        self.tiles = list(range(1, 16)) + [0]
        self.empty = 15
        self.shuffle()


if __name__ == "__main__":
    Puzzle15()