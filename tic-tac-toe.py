from termcolor import colored

board = list(range(1, 10))
players = {"user": "x", "computer": "o"}

def empty_board():
	return board.count(players["user"]) + board.count(players["computer"]) != 9


def print_board():
	row = 1
	for place in board:
		end = " "
		if row%3 == 0:
			end = "\n\n"
		row+=1
		
		if place == players["user"]:
			print(colored(f"[{place}]", "yellow"), end=end)
		elif place == players["computer"]:
			print(colored(f"[{place}]", "blue"), end=end)
		else:
			print(f"[{place}]", end=end)


def empty_place(board, move):
	if move in range(1, 10) and isinstance(board[move-1], int):
		return True
	return False


def make_move(board, player, move, testing=False):
	if empty_place(board, move):
		board[move-1] = player
		win = winner(board, player)
		if testing:
			board[move-1] = move
		return True, win
	return False, False


def winner(board, player):
	horizontal_win = ((0, 1, 2), (3, 4, 5), (6, 7, 8))
	vertical_win = ((0, 3, 6), (1, 4, 7), (2, 5, 8))
	diag_win = ((0, 4, 8), (2, 4, 6))
	win_cases = horizontal_win + vertical_win + diag_win

	for case in win_cases:
		win = True
		for element in case:
			if board[element] != player:
				win = False
				break
		if win:
			break
	return win


def computer():
	move = -1
	priority = ((1, 3, 7, 9), (5,), (2, 4, 6, 8))

	for win_case in range(1, 10):
		if make_move(board, players["computer"], win_case, True)[1]:
			move = win_case
			break
	
	if move == -1:
		for user_win_case in range(1, 10):
			if make_move(board, players["user"], user_win_case, True)[1]:
				move = user_win_case
				break

	if move == -1:
		for case in priority:
			for place in case:
				if move == -1 and empty_place(board, place): # Checks if a move is already found and the place if the place is empty
					move = place
					break

	return make_move(board, players["computer"], move)


while empty_board():
	print_board()
	inp = int(input("Move your token: "))
	moved, win = make_move(board, players["user"], inp)

	if not moved:
		print(f"[{inp}] is invalid! Try again! (1-9)")

	elif win:
		print(colored("!!!-You WON-!!!", "green"))
		break
	
	elif computer()[1]:
		print(colored("You LOST...", "red"))
		break

else:
	print(colored("Oops! It's a tie...", "magenta"))

print_board()