class WrongNumberOfPlayersError(Exception):
    pass

class NoSuchStrategyError(Exception):
    pass

def rps_game_winner(game):
    if len(game) != 2:
        raise WrongNumberOfPlayersError()

    player1_name, player1_move = game[0]
    player2_name, player2_move = game[1]

    valid_moves = ['R', 'P', 'S']

    if player1_move not in valid_moves or player2_move not in valid_moves:
        raise NoSuchStrategyError()

    if player1_move == player2_move:
        return player1_name + ' ' + player1_move

    if (player1_move == 'R' and player2_move == 'S') or \
       (player1_move == 'S' and player2_move == 'P') or \
       (player1_move == 'P' and player2_move == 'R'):
        return player1_name + ' ' + player1_move
    else:
        return player2_name + ' ' + player2_move
