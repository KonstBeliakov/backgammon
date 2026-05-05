import pygame
import math
from random import randint


class Slot:
    def __init__(self, game, idx):
        self.game = game
        self.idx = idx
        self.x = 100 + idx * 50 if (idx < 12) else 100 + (23 - idx) * 50
        self.y = 550 if idx < 12 else 50

    def is_possible_move(self):
        selected = self.game.selected
        brd = self.game.board
        return (selected is not None and (brd[self.idx][0] is None or brd[selected][0] == brd[self.idx] or brd[self.idx][1] < 2) and
            (selected + self.game.die1 == self.idx and not self.game.die1_used or selected + self.game.die2 == self.idx and not self.game.die2_used))

    def draw(self):
        game = self.game
        selected = game.selected == self.idx

        match game.board[self.idx][0]:
            case None:
                color = game.empty_slot_color
                count = 1
            case 'black':
                color = game.black_piece_color_selected if selected else game.black_piece_color
                count = game.board[self.idx][1]
            case 'white':
                color = game.white_piece_color_selected if selected else game.white_piece_color
                count = game.board[self.idx][1]

        for i in range(count):
            pygame.draw.circle(game.screen, color,
                                (self.x, self.y - i * 42 if self.idx < 12 else self.y + i * 42),
                                  game.CHIP_RADIUS, 0)
        if self.is_possible_move():
            shift = count - 1 if game.board[self.idx][0] is None or game.board[self.idx][0] != game.board[game.selected][0] else count
            pygame.draw.circle(game.screen, game.possible_move_color,
                                (self.x, self.y - shift * 42 if self.idx < 12 else self.y + shift * 42),
                                  game.CHIP_RADIUS // 2, 0)

    def update(self, event):
        mouse_pos = event.pos
                    
        distance = math.hypot(mouse_pos[0] - self.x, mouse_pos[1] - self.y)

        if distance <= self.game.CHIP_RADIUS:
            if self.game.selected is None and self.game.board[self.idx][0] == self.game.current_player_color:
                self.game.selected = self.idx
            elif self.is_possible_move():
                selected = self.game.selected
                d = self.idx - selected
                print(self.game.die1, self.game.die2, d)
                if self.game.die1 == d and not self.game.die1_used:
                    print('a')
                    self.game.die1_used = True
                elif self.game.die2 == d and not self.game.die2_used:
                    print('b')
                    self.game.die2_used = True
                print(self.game.die1_used, self.game.die2_used)

                if self.game.board[self.idx][0] != self.game.board[selected][0]: # eating enemy chip
                    if self.game.board[self.idx][0] == 'white':
                        self.game.free_white += 1
                    else:
                        self.game.free_black += 1
                    self.game.board[self.idx] = (self.game.board[selected][0], 0)
                self.game.board[self.idx] = (self.game.board[self.idx][0], self.game.board[self.idx][1] + 1)

                c = self.game.board[selected][1] - 1
                self.game.board[selected] = (self.game.board[selected][0] if c else None, c)
                
                self.game.selected = None

                print(self.game.die1_used, self.game.die2_used)
                if self.game.die1_used and self.game.die2_used:
                    print('c')
                    self.game.next_move()
            