from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.utils import get_color_from_hex

Window.clearcolor = get_color_from_hex("#101827")

class TicTacToeApp(App):
    def build(self):
        self.player = "X"
        self.board = [""] * 9
        self.score_x = 0
        self.score_o = 0
        self.game_over = False

        root = BoxLayout(orientation="vertical", padding=dp(18), spacing=dp(12))
        root.add_widget(Label(text="[b]MAX TIC TAC TOE[/b]", markup=True,
                              font_size="28sp", color=get_color_from_hex("#16C784"),
                              size_hint_y=0.15))
        self.status = Label(text="Se tou pa X pou kòmanse", font_size="20sp", size_hint_y=0.12)
        root.add_widget(self.status)
        self.score = Label(text="X : 0       O : 0", font_size="19sp", size_hint_y=0.12)
        root.add_widget(self.score)

        self.grid = GridLayout(cols=3, spacing=dp(8), size_hint=(1, 0.65))
        self.cells = []
        for i in range(9):
            btn = Button(text="", font_size="45sp", bold=True,
                         background_normal="", background_color=get_color_from_hex("#263449"),
                         color=get_color_from_hex("#FFFFFF"))
            btn.bind(on_press=lambda button, n=i: self.play(n))
            self.cells.append(btn)
            self.grid.add_widget(btn)
        root.add_widget(self.grid)

        restart = Button(text="NOUVO MATCH", font_size="18sp", size_hint_y=0.13,
                         background_normal="", background_color=get_color_from_hex("#16C784"),
                         color=get_color_from_hex("#101827"))
        restart.bind(on_press=self.new_game)
        root.add_widget(restart)

        reset_score = Button(text="REYAJISTRE NÒT YO", font_size="14sp", size_hint_y=0.10,
                             background_normal="", background_color=get_color_from_hex("#475569"))
        reset_score.bind(on_press=self.reset_scores)
        root.add_widget(reset_score)
        return root

    def play(self, index):
        if self.game_over or self.board[index] != "":
            return
        self.board[index] = self.player
        self.cells[index].text = self.player
        self.cells[index].color = get_color_from_hex("#16C784" if self.player == "X" else "#FBBF24")
        winner = self.check_winner()
        if winner:
            self.status.text = "Jwè " + winner + " genyen!"
            self.game_over = True
            if winner == "X":
                self.score_x += 1
            else:
                self.score_o += 1
            self.update_score()
            return
        if "" not in self.board:
            self.status.text = "Match nil!"
            self.game_over = True
            return
        self.player = "O" if self.player == "X" else "X"
        self.status.text = "Se tou pa " + self.player

    def check_winner(self):
        combos = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
        for a,b,c in combos:
            if self.board[a] == self.board[b] == self.board[c] != "":
                return self.board[a]
        return None

    def update_score(self):
        self.score.text = f"X : {self.score_x}       O : {self.score_o}"

    def new_game(self, instance):
        self.board = [""] * 9
        self.player = "X"
        self.game_over = False
        for cell in self.cells:
            cell.text = ""
            cell.background_color = get_color_from_hex("#263449")
            cell.color = get_color_from_hex("#FFFFFF")
        self.status.text = "Se tou pa X pou kòmanse"

    def reset_scores(self, instance):
        self.score_x = 0
        self.score_o = 0
        self.update_score()
        self.new_game(instance)

if __name__ == "__main__":
    TicTacToeApp().run()
