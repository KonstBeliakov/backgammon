import pygame
from random import randint
import math

from slot import Slot

BLACK = 'black'
WHITE = 'white'


class Game:
    def __init__(self):
        self.WIDTH, self.HEIGHT = 800, 800

        self.BG_COLOR = (125, 125, 125)
        self.empty_slot_color = (75, 75, 75)
        self.white_piece_color = (220, 220, 220)
        self.white_piece_color_selected = (255, 255, 220)
        self.black_piece_color = (0, 0, 0)
        self.black_piece_color_selected = (35, 35, 0)
        self.dice_color = (200, 200, 200)
        self.possible_move_color = (75, 150, 75)

        self.CHIP_RADIUS = 20

        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Backgamon")
        self.running = True

        self.free_white = 15
        self.free_black = 15
        self.board = [(None, 0) for _ in range(24)]
        self.board[3] = (BLACK, 3)
        self.board[12] = (WHITE, 2)

        self.font_basic = pygame.font.Font(None, 32) 

        self.current_player_color = WHITE

        self.die1 = randint(1, 6)
        self.die2 = randint(1, 6)
        self.die1_used = False
        self.die2_used = False

        self.selected = None

        self.slots = [Slot(self, i) for i in range(24)]
    
    def next_move(self):
        self.current_player_color = WHITE if self.current_player_color == BLACK else BLACK
        self.die1 = randint(1, 6)
        self.die2 = randint(1, 6)
        self.die1_used = False
        self.die2_used = False
    
    def update(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    for slot in self.slots:
                        slot.update(event)
                    

    def draw(self):
        self.screen.fill(self.BG_COLOR)

        for i in range(self.free_white):
            pygame.draw.circle(self.screen, self.black_piece_color, (100 + (i // 8) * 42, 150 + (i % 8) * 42), self.CHIP_RADIUS, 0)

        for i in range(self.free_black):
            pygame.draw.circle(self.screen, self.white_piece_color, (100 + 11 * 50 - (i // 8) * 42, 150 + (i % 8) * 42), self.CHIP_RADIUS, 0)

        for slot in self.slots:
            slot.draw()

        self.draw_dice()

        text_surface = self.font_basic.render(f"Evaluation: {self.evaluate(self.board)}", True, (10, 10, 10))
        text_rect = text_surface.get_rect(center=(100, 20))
        self.screen.blit(text_surface, text_rect)

        pygame.display.flip()

    def evaluate(self, board: list) -> int:
        s = 0
        for i in range(24):
            if board[i][0] == BLACK:
                s += board[i][1] * i
            elif board[i][0] == WHITE:
                s -= board[i][1] * i
        return s

    def generate_all_moves(self, board, die1, die2, color): # TODO
        '''returns: {move: [[int, int], [int, int]]: evaluation: int}'''
        pass

    def generate_all_possibilities(self, board, color): # TODO
        '''returns: {board: (possibility, evaluation)}'''
        for die1 in range(1, 7):
            for die2 in range(1, 7):
                self.generate_all_moves(board, die1, die2, color)

    def draw_dice(self):
        DICE_SIZE = 50

        DOT_POSITIONS = {
            1: [(50, 50)],
            2: [(30, 30), (70, 70)],
            3: [(30, 30), (50, 50), (70, 70)],
            4: [(30, 30), (30, 70), (70, 30), (70, 70)],
            5: [(30, 30), (30, 70), (50, 50), (70, 30), (70, 70)],
            6: [(30, 30), (30, 50), (30, 70), (70, 30), (70, 50), (70, 70)]
        }

        for x, y, dots, used in [(240, 300, self.die1, self.die1_used), (310, 300, self.die2, self.die2_used)]:
            pygame.draw.rect(self.screen, self.dice_color, (x, y, DICE_SIZE, DICE_SIZE), 0)
            pygame.draw.rect(self.screen, (10, 10, 10), (x, y, DICE_SIZE, DICE_SIZE), 3)

            if used:
                color = (170, 100, 100)
                pygame.draw.line(self.screen, color, (x, y), (x + DICE_SIZE, y + DICE_SIZE), 5)
                pygame.draw.line(self.screen, color, (x + DICE_SIZE, y), (x, y + DICE_SIZE), 5)

            for pos in DOT_POSITIONS[dots]:
                dot_x = x + (pos[0] * DICE_SIZE // 100)
                dot_y = y + (pos[1] * DICE_SIZE // 100)
                pygame.draw.circle(self.screen, (10, 10, 10), (dot_x, dot_y), 4)
