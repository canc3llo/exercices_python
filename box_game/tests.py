from pathlib import Path
from game import parse_game, move, is_win

def test_parse_game_structure():
    """Le dictionnaire de jeu correspond exactement aux consignes"""
    game = parse_game(Path('map/test_simple.txt'))
    print(game)
    assert isinstance(game, dict)
    assert set(game.keys()) == {"room", "player", "boxes"}
    assert isinstance(game["room"], list)
    assert isinstance(game["boxes"], set)
    assert isinstance(game["player"], tuple)


def test_parse_game_content():
    """Vérifier le parsing du jeu"""
    game = parse_game(Path('map/test_simple.txt'))

    assert len(game["room"]) == 6
    assert len(game["room"][0]) == 5

    assert game["player"] == (3, 3)
    assert (2, 3) in game["boxes"]

    assert game["room"][2][2] == "o"
    assert game["room"][0][0] == "#"

def test_is_position_valid():
    """Position valide"""
    game = parse_game(Path('map/test_simple.txt'))
    moved = move(game, "UP")
    assert moved

def test_is_position_valid_wall():
    """Position invalide - mur - droite"""
    game = parse_game(Path('map/test_simple.txt'))
    moved = move(game, "RIGHT")
    assert not moved

def test_is_position_valid_wall_2():
    """Position invalide - mur - haut"""
    game = parse_game(Path('map/test_simple.txt'))
    move(game, "UP")
    move(game, "UP")
    moved = move(game, "UP")
    assert not moved

def test_is_position_valid_wall_3():
    """Position invalide - mur - bas"""
    game = parse_game(Path('map/test_simple.txt'))
    move(game, "DOWN")
    moved = move(game, "DOWN")
    assert not moved

def test_is_position_valid_wall_4():
    """Position invalide - mur - gauche"""
    game = parse_game(Path('map/test_simple.txt'))
    move(game, "TOP")
    move(game, "LEFT")
    move(game, "LEFT")
    moved = move(game, "LEFT")
    assert not moved

def test_is_position_valid_check_box():
    """Position invalide - boite bloquée"""
    game = parse_game(Path('map/test_simple.txt'))
    move(game, "TOP")
    moved = move(game, "LEFT")
    assert moved
    moved = move(game, "LEFT")
    assert not moved

def test_is_position_valid_out_of_bounds():
    """Position invalide - boite bloquée"""
    game = parse_game(Path('map/test_simple.txt'))
    # On retire un mur pour laisser un espace libre vers le vide
    game['room'][1][0] = '.'
    move(game, "UP")
    move(game, "UP")
    move(game, "LEFT")
    move(game, "LEFT")
    moved = move(game, "LEFT")
    assert moved
    moved = move(game, "LEFT")
    assert not moved

def test_move_player_into_empty_space():
    """Positionnement du joueur"""
    game = parse_game(Path('map/test_simple.txt'))
    move(game, "LEFT")
    assert game["player"] == (2, 3)

def test_move_push_box():
    """Déplacement du joueur et de la boite poussée"""
    game = parse_game(Path('map/test_simple.txt'))
    move(game, "LEFT")
    assert (1, 3) in game["boxes"]
    assert game["player"] == (2, 3)

def test_blocked_move():
    """Séquence de déplacement avec blocage"""
    game = parse_game(Path('map/test_simple.txt'))
    moved = move(game, "UP")
    assert moved is True
    assert game["player"] == (3, 2)

    move(game, "LEFT")  # valide
    move(game, "LEFT")  # valide
    moved = move(game, "LEFT")  # bloqué
    assert moved is False


def test_is_win_false():
    """Faux si pas placé les boites sur les zones"""
    game = parse_game(Path('map/test_simple.txt'))
    assert not is_win(game)


def test_is_win_true():
    """Séquence de mouvements gagnante"""
    game = parse_game(Path('map/test_simple.txt'))
    move(game, "DOWN")
    move(game, "LEFT")
    move(game, "UP")
    print(game)
    assert is_win(game)

def test_move_invalid_direction():
    """Mauvaise direction"""
    game = parse_game(Path('map/test_simple.txt'))
    moved = move(game, "UPWARD")
    assert moved is False

def test_game_complex_is_win():
    game = parse_game(Path('map/test_complexe.txt'))
    moves = [
             'LEFT', 'UP', 'UP', 'RIGHT', 'RIGHT', 'RIGHT', 'DOWN', 'DOWN',
             'LEFT', 'LEFT', 'UP', 'LEFT', 'LEFT', 'DOWN', 'RIGHT', 'RIGHT',
             'RIGHT', 'LEFT', 'DOWN', 'LEFT', 'DOWN', 'RIGHT'
            ]
    for m in moves:
        move_ok = move(game, m)
        assert move_ok, f"Move {m} a échoué"

    assert is_win(game), "Le jeu aurait du être terminé"

def test_game_complex_is_not_finished():
    game = parse_game(Path('map/test_complexe.txt'))
    moves = [
             'LEFT', 'UP', 'UP', 'RIGHT', 'RIGHT', 'RIGHT', 'DOWN', 'DOWN'
            ]
    for m in moves:
        move_ok = move(game, m)
        assert move_ok, f"Move {m} a échoué"

    assert not is_win(game), "Le jeu n'aurait pas du être terminé"


