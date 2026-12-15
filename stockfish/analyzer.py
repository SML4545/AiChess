import chess.engine

board = chess.Board()
engine = chess.engine.SimpleEngine.popen_uci(
    "/usr/games/stockfish"
)

info = engine.analyse(board, chess.engine.Limit(depth=15))
print(info)