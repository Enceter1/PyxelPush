import pyxel

# Player logic :
# Player moves in four direction, one tile when an arrow key is just pressed. Before he moves, checks if there is a box in front of him. If it's
# the case, checks if there is empty case in front of the box. If it's the case move both player and box. 
# 
# Level import logic :
# custom Class named level, with const for win conditions (number of boxes), path to the level config (.txt)
# dictionary char_to_sprite that associates each characters with its sprite location in the world_sprites.pyxres
# list levels of all level
# index level_index
# function level_init(level: int) that take the level config, and create a list current_level 








class App:
    def __init__(self):
        pyxel.init(800, 800, "Pyxel push")
        
        pyxel.run(self.update, self.draw)

    def update(self):
        self.x = (self.x + 1) % pyxel.width

    def draw(self):
        pyxel.cls(0)
        

App()