"""Plantilla con las funciones que el alumnado debe completar para M3.

La capa gráfica llama a estas funciones para mover el estado del juego. No es
necesario crear clases; basta con manipular listas, diccionarios y tuplas.
"""
from __future__ import annotations

import random
from typing import Dict, List, Tuple

STATE_HIDDEN = "hidden"
STATE_VISIBLE = "visible"
STATE_FOUND = "found"

Card = Dict[str, str]
Board = List[List[Card]]
Position = Tuple[int, int]
GameState = Dict[str, object]


def build_symbol_pool(rows: int, cols: int) -> List[str]:
    """Crea la lista de símbolos necesaria para rellenar todo el tablero.

    Sugerencia: parte de un listado básico de caracteres y duplícalo tantas
    veces como parejas necesites. Después baraja el resultado.
    """

    total_cards = rows * cols
    total_pairs = total_cards // 2

    # Usamos letras y números como base de símbolos
    base_symbols = []
#   #Primero letras mayúsculas
    for i in range(26):
        base_symbols.append(chr(ord("A") + i))    # chr(ord("A") + i) convierte un número en una letra consecutiva
    #Luego números                               # - ord("A") da el código numérico de "A" (65)
    for i in range(10):                           # - sumando i avanzamos en el alfabeto (65+i)
        base_symbols.append(str(i))               # - chr(...) transforma ese número otra vez en letra
   
    # Seleccionamos los símbolos necesarios
    symbols_needed = base_symbols[:total_pairs]   # Tomamos solo los primeros 'total_pairs' símbolos de la lista base

    # Duplicamos cada símbolo para formar las parejas
    symbol_pool = []
    for symbol in symbols_needed:
        symbol_pool.append(symbol)
        symbol_pool.append(symbol)

    # Barajamos la lista final
    random.shuffle(symbol_pool)

    return symbol_pool



def create_game(rows: int, cols: int) -> GameState:
    """Genera el diccionario con el estado inicial del juego.

    El estado debe incluir:
    - ``board``: lista de listas con cartas (cada carta es un dict con
    -``symbol`` y ``state``).
    - ``pending``: lista de posiciones descubiertas en el turno actual.
    - ``moves``: contador de movimientos realizados.
    - ``matches``: parejas acertadas.
    - ``total_pairs``: número total de parejas disponibles.
    - ``rows`` / ``cols``: dimensiones del tablero.
    """

    # Cada carta tiene un simbolo y un estado {symbol:simbolo,state:"Hidden"}
    symbols = build_symbol_pool(rows, cols)
    board = []
    aux = 0

    for i in range(rows):
        row = []
    for j in range(cols):
        Card = {"symbol": symbols[aux], "state": STATE_HIDDEN}
        row.append(Card)
        aux += 1
    board.append(row)

    game_state = GameState = {
        "board": board,
        "pending": [],
        "moves": 0,
        "matches": 0,
        "total_pairs": (rows * cols // 2),
        "rows": rows,
        "cols": cols
}

    return game_state


def reveal_card(game: GameState, row: int, col: int) -> bool:
    """Intenta descubrir la carta ubicada en ``row``, ``col``.

    Debe devolver ``True`` si el estado ha cambiado (es decir, la carta estaba
    oculta y ahora está visible) y ``False`` en cualquier otro caso. No permitas
    dar la vuelta a más de dos cartas simultáneamente.
    """
    # Verificar que las coordenadas están dentro del tablero
    if not (0 <= row < game["rows"] and 0 <= col < game["cols"]):
        return False #devuelve falso si están fuera del tablero
    # Obtener la carta en la posición dada
    card = game[row][col]
    #Comrpobar si la carta está oculta
    if card["state"] != STATE_HIDDEN:
        return False #devuelve falso si la carta no está oculta
    #COmprueba si hay más de dos cartas boca arriba
    if len(game["pending"]) >= 2: 
        return False #devuelve falso si las hay
    #Hace visible la carta 
    card["state"] = STATE_VISIBLE
    #Añade la carta a las pendientes
    game["pending"].append(row, col)
    #Devuelve True si se ha descubierto la carta
    return True

    
def resolve_pending(game: GameState) -> Tuple[bool, bool]:
    """Resuelve el turno si hay dos cartas pendientes.

    Devuelve una tupla ``(resuelto, pareja_encontrada)``. Este método debe
    ocultar las cartas si son diferentes o marcarlas como ``found`` cuando
    coincidan. Además, incrementa ``moves`` y ``matches`` según corresponda.
    """
    #Comprueba si hay dos cartas pendientes para comprobar si son pareja o no
    if len(game["pending"]) < 2:
        return (False, False) #Cuando no hay suficientes cartas para resolver
    #Obtiene las posiciones de las cartas pendientes
    pos1, pos2 = game["pending"]
    card1 = game["board"][pos1[0][pos1[1]]]
    card2 = game["board"][pos2[0][pos2[1]]]
    game["moves"] += 1 #Contador de movimientos, incrementa en 1
    #Comprueba si las cartas son pareja o no
    if card1["symbol"] == card2["symbol"]:
        card1["state"] = STATE_FOUND
        card2["state"] = STATE_FOUND
        game["matches"] +=1 #Cuenta las parejas encontradas
        game["pending"] = [] #Limpia las cartas pendientes
        return (True, True) #Devuelve True porque se ha encontrado una pareja
    else: 
        card1["state"] = STATE_HIDDEN
        card2["state"] = STATE_HIDDEN
        game["pending"] = [] #Limpia las cartas pendientes
        return (True, False) #Devuelve False porque no se ha encontrado una pareja
    



def has_won(game: GameState) -> bool:
    """Indica si se han encontrado todas las parejas."""
    #Devuelve True cuando las parejas encontradas alcanzan el total de parejas
    return game["matches"] == game["total_pairs"]
