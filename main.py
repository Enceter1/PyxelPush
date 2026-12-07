# Import libraries
import pyxel
import pandas as pd

# Import custom classes

from world import World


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

    # ------Base pyxel func--------
    def __init__(self):
        pyxel.init(800, 800, "Pyxel push")

        # -------Objects------
        world = World()

        # -------Variables-------
        # --Level--
        level_index : int
        level_layout : pd.DataFrame
        running_level_layout : pd.DataFrame
        level_wincon : int

        # --Player--
        current_score : int = 0

        # --Ressources--
        # "#" = wall, " " = floor, "." = objective, "$" = box, "*" = box on objective, "@" = player, "+" = player on objective
        level_char_tileset = {
            "#" : (16, 0),
            " ": (0, 32),
            ".": (0, 16),
            "$": (32, 0),
            "*": (48, 0),
            "@": (32,16),
            "+": (16, 16)

        }
        


        pyxel.run(self.update, self.draw)

    def update(self):
        pass

    def draw(self):
        pyxel.cls(0)

    # ------Custom func-------

    # --Game logic--


    
        

App()