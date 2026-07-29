import random

import pygame as pg
from kingdom import Kingdom


pg.init()
reso = (1000, 700)
screen = pg.display.set_mode(reso)
pg.display.set_caption("King of the Dead")
font = pg.font.SysFont("Arial", 36)



clock = pg.time.Clock()
running = True
kingdom = Kingdom()
title_font = pg.font.SysFont("Arial", 34)
font = pg.font.SysFont("Arial", 18)
small_font = pg.font.SysFont("Arial", 18)
section_font = pg.font.SysFont("Georgia", 17, bold=True)


buttons = {
    "heal": pg.Rect(705, 110, 210, 38), 
    "raise": pg.Rect(705, 160, 210, 38),
    "taxes": pg.Rect(705, 210, 210, 38),
    "food": pg.Rect(705, 260, 210, 38),
    "end_day": pg.Rect(705, 310, 210, 38)
}

message = ""

end_reason = ""
restart_button = pg.Rect(370, 430, 260, 45)
quit_button = pg.Rect(370, 490, 260, 45)

game_state = "normal"
attack_buttons = {
    "pay": pg.Rect(370, 330, 260, 45),
    "fight": pg.Rect(370, 390, 260, 45), 
    "negotiate": pg.Rect(370,450,260,45)
}

falling_numbers = []
number_font = pg.font.SysFont("Arial", 26, bold=True)

stats_panel = pg.Rect(20, 70, 300, 300)
image_panel = pg.Rect(340, 70, 300, 300)
actions_panel = pg.Rect(660, 70, 300, 300)
population_panel = pg.Rect(20, 390, 940, 130)
message_panel = pg.Rect(20, 540, 940, 150)


def wrap_text(text, font, max_width):
    words = text.split()
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + word + " "

        if font.size(test_line)[0] <= max_width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word + " "

    lines.append(current_line)

    return lines
def check_game_end(kingdom):
    #Returns the new game state and reason if the game has ended.
    if kingdom.fear >= 75:
        return "game_over", "The peasants revolt out of fear, your reign is over."
    if kingdom.plague_strength >= 1.0:
        return "game_over", "The plague reaches its maximal strength. The kingdom is destroyed"
    if kingdom.day > 30:
        return "victory", "You survived 30 days as the King of the Dead"
    
    return "normal", ""

def draw_dark_keep(screen):
    """Draws a simple pixel-art dark fantasy castle."""
    base_x = 435
    base_y = 170
    block = 20

    dark_stone = (55, 55, 70)
    roof = (80, 20, 30)
    window = (220, 160, 60)

    # Main tower
    pg.draw.rect(screen, dark_stone, (base_x, base_y, block * 4, block * 7))

    # Side towers
    pg.draw.rect(screen, dark_stone, (base_x - 50, base_y + 40, block * 2, block * 5))
    pg.draw.rect(screen, dark_stone, (base_x + 90, base_y + 40, block * 2, block * 5))

    # Roofs
    pg.draw.polygon(screen, roof, [(base_x, base_y), (base_x + 40, base_y - 50), (base_x + 80, base_y)])
    pg.draw.polygon(screen, roof, [(base_x - 50, base_y + 40), (base_x - 30, base_y), (base_x - 10, base_y + 40)])
    pg.draw.polygon(screen, roof, [(base_x + 90, base_y + 40), (base_x + 110, base_y), (base_x + 130, base_y + 40)])

    # Door and windows
    pg.draw.rect(screen, (20, 10, 10), (base_x + 25, base_y + 100, 30, 40))
    pg.draw.rect(screen, window, (base_x + 15, base_y + 35, 15, 25))
    pg.draw.rect(screen, window, (base_x + 50, base_y + 35, 15, 25))

while running:
    screen.fill((20, 15, 25))
    title = title_font.render("King of the Dead", True, (220, 220, 190))

    screen.blit(title, (360, 15))

    if random.random() < 0.3:
        falling_numbers.append({
            "x": random.randint(0, reso[0]),
            "y": -20,
            "speed": random.randint(2, 6)
        })

    for num in falling_numbers:
        num["y"] += num["speed"]
        text = number_font.render("67", True, (255, 215, 0))
        screen.blit(text, (num["x"], num["y"]))

    falling_numbers = [n for n in falling_numbers if n["y"] < reso[1] + 20]

    panel_color = (45, 35, 45)
    border_color = (150, 120, 80)

    for panel in [stats_panel, image_panel, actions_panel, population_panel, message_panel]:
        pg.draw.rect(screen, panel_color, panel)
        pg.draw.rect(screen, border_color, panel, 3)

    for event in pg.event.get():
        if event.type == pg.MOUSEBUTTONDOWN:
            if game_state == "normal":
                if buttons["heal"].collidepoint(event.pos):
                    message = kingdom.send_healers()
                elif buttons["raise"].collidepoint(event.pos):
                    message = kingdom.raise_undead()
                elif buttons["taxes"].collidepoint(event.pos):
                    message = kingdom.collect_taxes()
                elif buttons["food"].collidepoint(event.pos):
                    message = kingdom.buy_food()
                elif buttons["end_day"].collidepoint(event.pos):
                    message = kingdom.end_turn()

                    if (kingdom.day - 1) % 5 == 0:
                        game_state = "crusader_attack"
            elif game_state == "crusader_attack":
                if attack_buttons["pay"].collidepoint(event.pos):
                    message = kingdom.pay_ransom()
                    game_state = "normal"
                
                elif attack_buttons["fight"].collidepoint(event.pos):
                    message = kingdom.fight_crusaders()
                    game_state = "normal"
                
                elif attack_buttons["negotiate"].collidepoint(event.pos):
                    kingdom.threat += 5
                    message = "The crusaders laugh at your attempt to negotiate. The threat level increases by 5."
            elif game_state in ["game_over", "victory"]:
                if restart_button.collidepoint(event.pos):
                    kingdom = Kingdom()
                    message = ""
                    end_reason = ""
                    game_state = "normal"

                elif quit_button.collidepoint(event.pos):
                    running = False

        if event.type == pg.QUIT:
            running = False
    
    
    stats = [
        f"Day: {kingdom.day}",
        f"Healthy Peasants: {kingdom.healthy}",
        f"Infected Peasants: {kingdom.infected}",
        f"Dead Peasants: {kingdom.dead}",
        f"Undead Army: {kingdom.undead}",
        f"Gold: {kingdom.gold}",
        f"Food: {kingdom.food}",
        f"Fear: {kingdom.fear}",
        f"Plague Level: {kingdom.plague_strength:.2f}",
        f"Threat Level: {kingdom.threat}"
    ]
    y = 115
    for line in stats:
        text = font.render(line, True, "white")
        screen.blit(text, (30, y))
        y += 25
    
    

    labels = {
        "heal": "Send Healers",
        "raise": "Raise Undead",
        "taxes": "Collect Taxes",
        "food": "Buy Food",
        "end_day": "End Day"
    }

    screen.blit(section_font.render("KINGDOM", True, "gold"), (30, 80))

    screen.blit(section_font.render("ACTIONS", True, "gold"), (670, 80))

    screen.blit(section_font.render("POPULATION", True, "gold"), (30, 400))

    screen.blit(section_font.render("ROYAL CHRONICLE", True, "gold"), (30, 550))
    
    draw_dark_keep(screen)

    for key, rect in buttons.items():
        pg.draw.rect(screen, (90, 40, 40), rect)
        pg.draw.rect(screen, (190, 140, 80), rect, 2)
        text = small_font.render(labels[key], True, "white")
        screen.blit(text, (rect.x + 50, rect.y + 10))


    message_box = pg.Rect(30, 573, 915, 110)
    pg.draw.rect(screen, (30, 30, 30), message_box)

    wrapped_lines = wrap_text(message, small_font, 880)

    y = 575
    for line in wrapped_lines[:5]:
        text = small_font.render(line, True, "white")
        screen.blit(text, (45, y))
        y += 18

    screen.blit(small_font.render("Healthy", True, "white"), (50, 420))
    healthy_display = min(kingdom.healthy // 5, 20)

    for i in range(healthy_display):
        x = 50 + (i % 8) * 25
        y = 460 + (i//8) *22
        pg.draw.circle(screen, (80, 180, 90), (x,y), 8)

    screen.blit(small_font.render("Infected", True, "white"), (400, 420))
    infected_display = min(kingdom.infected, 20)
    for i in range (infected_display):
        x = 400 + (i % 8) *25
        y = 460 + (i//8)*25
        pg.draw.circle(screen, (120, 40, 140), (x,y), 8)
    
    screen.blit(small_font.render("Undead", True, "white"), (750, 420))
    undead_display = min(kingdom.undead, 20)
    for i in range (undead_display):
        x = 750 + (i % 8) *25
        y = 460 + (i//8) *25
        pg.draw.circle(screen, (90, 90, 90), (x,y), 8)

    
    if game_state == "crusader_attack":
        overlay = pg.Surface(reso)
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        popup = pg.Rect(250, 160, 500, 380)
        pg.draw.rect(screen, (40, 20, 20), popup)
        pg.draw.rect(screen, (200, 200, 200), popup, 3)

        title = title_font.render("THE CRUSADERS APPROACH", True, "white")
        screen.blit(title, (290, 190))

        threat_text = font.render(f"Threat Level: {kingdom.threat}", True, "white")
        screen.blit(threat_text, (390, 250))

        options_text = small_font.render("Choose your response, Your Majesty:", True, "white")
        screen.blit(options_text, (375, 290))

        attack_labels = {
            "pay": "Pay Ransom",
            "fight": "Fight with Undead",
            "negotiate": "Negotiate"
        }

        for key, rect in attack_buttons.items():
            pg.draw.rect(screen, (70, 40, 40), rect)
            pg.draw.rect(screen, (180, 180, 180), rect, 2)
            text = font.render(attack_labels[key], True, "white")
            screen.blit(text, (rect.x + 25, rect.y + 10))
    if game_state == "normal":
        new_state, reason = check_game_end(kingdom)
        if new_state != "normal":
            game_state = new_state
            end_reason = reason

    if game_state in ["game_over", "victory"]:
        overlay = pg.Surface(reso)
        overlay.set_alpha(220)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))

        popup = pg.Rect(250, 150, 500, 420)
        pg.draw.rect(screen, (35, 20, 25), popup)
        pg.draw.rect(screen, (200, 200, 200), popup, 3)

        if game_state == "victory":
            title_text = "VICTORY"
        else:
            title_text = "KINGDOM FALLEN"

        title = title_font.render(title_text, True, "white")
        screen.blit(title, (390, 190))

        reason_lines = wrap_text(end_reason, font, 420)

        y = 260
        for line in reason_lines:
            text = font.render(line, True, "white")
            screen.blit(text, (300, y))
            y += 28

        pg.draw.rect(screen, (60, 60, 60), restart_button)
        pg.draw.rect(screen, (180, 180, 180), restart_button, 2)
        restart_text = font.render("Restart", True, "white")
        screen.blit(restart_text, (455, 440))

        pg.draw.rect(screen, (60, 60, 60), quit_button)
        pg.draw.rect(screen, (180, 180, 180), quit_button, 2)
        quit_text = font.render("Quit", True, "white")
        screen.blit(quit_text, (475, 500))

     
    pg.display.flip()
    clock.tick(60)

pg.quit()