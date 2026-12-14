import chess


class ChessGame():

    def __init__(self, fen: str = chess.STARTING_FEN):
        print("Игра началась")
        self.board = chess.Board(fen)

    def make_move(self, move: str) -> dict:
        # ход в формате e2e4
        try:
            self.board.push_uci(move)
        except ValueError:
            raise Exception({"result": "Невозможный ход"})

        return {"success": True}

    def get_info(self) -> dict:
        # возвращает состояние доски в виде нотации fen
        return {"info": self.board.fen()}



