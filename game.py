import pygame


class Game:
    def __init__(self):
        self.WIDTH, self.HEIGHT = 800, 800
        self.BG_COLOR = (125, 125, 125)
        self.empty_slot_color = (75, 75, 75)
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Backgamon")
        self.running = True

        self.free_white = 15
        self.free_black = 15
        self.board = [(None, 0) for _ in range(24)]
        self.board[3] = ('black', 3)
        self.board[12] = ('white', 2)

        self.white_piece_color = (255, 255, 255)
        self.black_piece_color = (0, 0, 0)
        
    
    def update(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def draw(self):
        self.screen.fill(self.BG_COLOR)

        for i in range(self.free_white):
            pygame.draw.circle(self.screen, self.white_piece_color, (100 + (i // 8) * 42, 150 + (i % 8) * 42), 20, 0)

        for i in range(self.free_black):
            pygame.draw.circle(self.screen, self.black_piece_color, (100 + 11 * 50 - (i // 8) * 42, 150 + (i % 8) * 42), 20, 0)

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

        pygame.display.flip()
