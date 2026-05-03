import pygame
from random import randint


BLACK = 'black'
WHITE = 'white'


class Game:
    def __init__(self):
        self.WIDTH, self.HEIGHT = 800, 800

        self.BG_COLOR = (125, 125, 125)
        self.empty_slot_color = (75, 75, 75)
        self.white_piece_color = (255, 255, 255)
        self.black_piece_color = (0, 0, 0)
        self.dice_color = (200, 200, 200)

        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Backgamon")
        self.running = True

        self.free_white = 15
        self.free_black = 15
        self.board = [(None, 0) for _ in range(24)]
        self.board[3] = (BLACK, 3)
        self.board[12] = (WHITE, 2)

        self.font_basic = pygame.font.Font(None, 32) 

        self.die1 = randint(1, 6)
        self.die2 = randint(1, 6)
        
    
    def update(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def draw(self):
        self.screen.fill(self.BG_COLOR)

        for i in range(self.free_white):
            pygame.draw.circle(self.screen, self.black_piece_color, (100 + (i // 8) * 42, 150 + (i % 8) * 42), 20, 0)

        for i in range(self.free_black):
            pygame.draw.circle(self.screen, self.white_piece_color, (100 + 11 * 50 - (i // 8) * 42, 150 + (i % 8) * 42), 20, 0)

        for i in range(12):
            match self.board[i][0]:
                case None:
                    color = self.empty_slot_color
                    count = 1
                case 'black':
                    color = self.black_piece_color
                    count = self.board[i][1]
                case 'white':
                    color = self.white_piece_color
                    count = self.board[i][1]

            for j in range(count):
                pygame.draw.circle(self.screen, color, (100 + i * 50, 550 - j * 42), 20, 0)
        
        for i in range(12):
            match self.board[12 + i][0]:
                case None:
                    color = self.empty_slot_color
                    count = 1
                case 'black':
                    color = self.black_piece_color
                    count = self.board[12 + i][1]
                case 'white':
                    color = self.white_piece_color
                    count = self.board[12 + i][1]

            for j in range(count):
                pygame.draw.circle(self.screen, color, (100 + (11 - i) * 50, 50 + j * 42), 20, 0)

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


    def draw_dice(self):
        DICE_SIZE = 50

        x1, y1 = 240, 300
        pygame.draw.rect(self.screen, self.dice_color, (x1, y1, DICE_SIZE, DICE_SIZE), 0)
        pygame.draw.rect(self.screen, (10, 10, 10), (x1, y1, DICE_SIZE, DICE_SIZE), 3)
        x2, y2 = 310, 300
        pygame.draw.rect(self.screen, self.dice_color, (x2, y2, DICE_SIZE, DICE_SIZE), 0)
        pygame.draw.rect(self.screen, (10, 10, 10), (x2, y2, DICE_SIZE, DICE_SIZE), 3)

        DOT_POSITIONS = {
            1: [(50, 50)],
            2: [(30, 30), (70, 70)],
            3: [(30, 30), (50, 50), (70, 70)],
            4: [(30, 30), (30, 70), (70, 30), (70, 70)],
            5: [(30, 30), (30, 70), (50, 50), (70, 30), (70, 70)],
            6: [(30, 30), (30, 50), (30, 70), (70, 30), (70, 50), (70, 70)]
        }

        for pos in DOT_POSITIONS[self.die1]:
            dot_x1 = x1 + (pos[0] * DICE_SIZE // 100)
            dot_y1 = y1 + (pos[1] * DICE_SIZE // 100)
            pygame.draw.circle(self.screen, (10, 10, 10), (dot_x1, dot_y1), 4)
        
        for pos in DOT_POSITIONS[self.die2]:
            dot_x2 = x2 + (pos[0] * DICE_SIZE // 100)
            dot_y2 = y2 + (pos[1] * DICE_SIZE // 100)
            pygame.draw.circle(self.screen, (10, 10, 10), (dot_x2, dot_y2), 4)
