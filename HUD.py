import pygame
import pygame.font
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from alien_invasion import AlienInvasion

class HUD:
    def __init__(self, game):
        self.game = game
        self.settings = game.settings
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.stats = game.stats
        self.font = pygame.font.Font(self.settings.font_file, self.settings.HUD_font_size)
        self.padding = 20
        self.update_scores()
        self.setup_life_image()
        self.update_level()
        self.update_weapon()

    def setup_life_image(self):
        self.life_image = pygame.image.load(self.settings.ship)
        self.life_image = pygame.transform.scale(self.life_image, (self.settings.ship_width, self.settings.ship_height))
        self.life_rect = self.life_image.get_rect()
    
    def update_scores(self):
        self._update_max_score()
        self._update_score()
        self._update_hi_score()

    def _update_score(self):
        score_str = f'Score: {self.stats.score: ,.0f}'
        self.score_image = self.font.render(score_str, True, self.settings.text_color, None)
        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.boundaries.right - self.padding
        self.score_rect.top = self.max_score_rect.bottom + self.padding
    
    def _update_max_score(self):
        max_score_str = f'Max Score: {self.stats.max_score: ,.0f}'
        self.max_score_image = self.font.render(max_score_str, True, self.settings.text_color, None)
        self.max_score_rect = self.max_score_image.get_rect()
        self.max_score_rect.right = self.boundaries.right - self.padding
        self.max_score_rect.top = self.padding
    
    def _update_hi_score(self):
        hi_score_str = f'Hi Score: {self.stats.hi_score: ,.0f}'
        self.hi_score_image = self.font.render(hi_score_str, True, self.settings.text_color, None)
        self.hi_score_rect = self.hi_score_image.get_rect()
        self.hi_score_rect.midtop = (self.boundaries.centerx, self.padding)

    def update_level(self):
        level_str = f'Level: {self.stats.level: ,.0f}'
        self.level_image = self.font.render(level_str, True, self.settings.text_color, None)
        self.level_rect = self.level_image.get_rect()
        self.level_rect.left =  self.padding
        self.level_rect.top = self.life_rect.bottom + self.padding

    def update_weapon(self):
        arsenal = self.game.arsenal
        mode_name = "Multishot [C]" if arsenal.fire_mode == 3 else "Single Shot [X]"
        mode_color = (255, 215, 0) if arsenal.fire_mode == 3 else self.settings.text_color

        mode_text = f'Mode {mode_name}'
        self.mode_image = self.font.render(mode_text, True, mode_color, None)
        self.mode_rect = self.mode_image.get_rect()
        self.mode_rect.left = self.padding
        self.mode_rect.top = self.level_rect.bottom + self.padding

        if arsenal.cooldown:
            cooldown_countdown = arsenal.get_cooldown_remaining()
            spread_text = f'Multishot Cooldown: {cooldown_countdown:.1f}s'
            spread_color = (255, 80, 80)
        else:
            spread_text = f'Multishot Left: {arsenal.spread_shots_remaining}/{self.settings.spread_max_shots}'
            spread_color = (120, 255, 120)

        self.spread_image = self.font.render(spread_text, True, spread_color, None)
        self.spread_rect = self.spread_image.get_rect()
        self.spread_rect.left = self.padding
        self.spread_rect.top = self.mode_rect.bottom + 10

    def draw_instructions(self):
        popup = pygame.Rect(0, 0, 1000, 270)
        popup.center = self.boundaries.center
        pygame.draw.rect(self.screen, (15, 20, 40), popup)
        pygame.draw.rect(self.screen, (255, 215, 0), popup, 3)

        instructions = [
            "How To Play",
            "Fire:[Spacebar] | Single Shot: [X] | Multishot: [C]",
            "Max 5 Bullets On Screen at Once",
            "Multishot: 5 shots with 5-Second Cooldown",
            "Weak Aliens: 1 HP (50pts) | Armored Aliens: 3 HP (75pts)",
            "Press SPACE or ENTER to takeoff!"
        ]

        y_pos = popup.top + 25
        for text in instructions:
            tint = (255, 215, 0) if text == "How To Play" else self.settings.text_color
            text_image = self.font.render(text, True, tint, None)
            self.screen.blit(text_image, text_image.get_rect(centerx = popup.centerx, top = y_pos))
            y_pos += 42

    def draw_lives(self):
        current_x = self.padding
        current_y = self.padding
        for _ in range(self.stats.ships_left):
            self.screen.blit(self.life_image, (current_x, current_y))
            current_x += self.life_rect.width + self.padding

    def draw_game_over(self):
        popup = pygame.Rect(0, 0, 760, 140)
        popup.centerx = self.boundaries.centerx
        popup.bottom = self.boundaries.centery - 45
        pygame.draw.rect(self.screen, (15, 20, 40), popup)
        pygame.draw.rect(self.screen, (255, 80, 80), popup, 3)

        game_over = [
            "GAME OVER",
            f'Final Score: {self.stats.score:,.0f} | Click Start to Play Again'
        ]

        y_pos = popup.top + 25
        for text in game_over:
            tint = (255, 80, 80) if text == "GAME OVER" else self.settings.text_color
            text_image = self.font.render(text, True, tint, None)
            self.screen.blit(text_image, text_image.get_rect(centerx = popup.centerx, top = y_pos))
            y_pos += 48

    def draw(self):
        self.screen.blit(self.hi_score_image,self.hi_score_rect)
        self.screen.blit(self.max_score_image,self.max_score_rect)
        self.screen.blit(self.score_image,self.score_rect)
        self.screen.blit(self.level_image,self.level_rect)
        self.screen.blit(self.mode_image,self.mode_rect)
        self.screen.blit(self.spread_image,self.spread_rect)
        self.draw_lives()