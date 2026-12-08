# Import libraries
import pyxel
import pandas as pd
from enum import Enum

# Import custom classes

from world import World



class App:

    # ------Custom classes---------
    class GameScenes(Enum):           
        MAIN_MENU = 1
        MAIN = 2

    # ------Base pyxel func--------
    def __init__(self):
        self.window_height = 368
        self.window_width = 368

        pyxel.init(self.window_width, self.window_height, "Pyxel push")

        # -------Objects------
        self.world = World()
        
        # -------Variables-------
        # --Game--
       
        self.current_scene = self.GameScenes.MAIN

        # --Level--
        self.level_index : int = 0
        self.level_layout : pd.DataFrame
        self.running_level_layout : pd.DataFrame
        self.level_wincon : int
        # Where we start drawing the level
        self.x_start = 100
        self.y_start = 100

        # --Player--
        self.current_score : int = 0

        # --Ressources--
        
        # "#" = wall, " " = floor, "." = objective, "$" = box, "*" = box on objective, "@" = player, "+" = player on objective
        self.level_char_tileset = {
            "#" : (16, 0),
            " ": (0, 32),
            ".": (0, 16),
            "$": (32, 0),
            "*": (48, 0),
            "@": (32,16),
            "+": (16, 16)

        }

        self.tilemaps = {
            "MAIN_BACKGROUND" : 0
        }
        
        self.level_init(self.level_index)

        pyxel.run(self.update, self.draw)

    def update(self):
        match self.current_scene:

            case self.GameScenes.MAIN_MENU:
                pass

            case self.GameScenes.MAIN :
                pass

    def draw(self):
        pyxel.cls(0)
        self.draw_scene(self.current_scene)

    # ------Custom func-------

    # --Game logic--
    def level_init(self, level):
        pyxel.load("resources/main_game.pyxres")
        self.level_wincon, self.level_layout = self.world.get_level(level)

        self.running_level_layout = self.level_layout.copy()

        print("from level init wincon : ", self.level_wincon)
        print("from level init running level layout: ", self.running_level_layout)

        self.current_score = 0


    # --Draw logic--

    def draw_scene(self, scene):
        match scene:

            case self.GameScenes.MAIN_MENU:
                pass

            case self.GameScenes.MAIN:
                self.draw_main()
    

    
    def draw_main(self):
        print(self.__dict__)
        # Draw background
        pyxel.bltm(0,0, self.tilemaps["MAIN_BACKGROUND"], 0, 0, self.window_width, self.window_height, scale=2)

        # Draw map
        sprite_size = 16

        for rows in range(len(self.running_level_layout)):
            print("from draw_main : rows", rows)

            for col in range(len(self.running_level_layout.columns)):

                if str(self.running_level_layout.iloc[rows, col]) in self.level_char_tileset:
                    u, v = self.level_char_tileset[str(self.running_level_layout.iloc[rows, col])]
                    pyxel.blt(self.x_start + col * sprite_size, self.y_start + rows * sprite_size, 0, u, v, sprite_size, sprite_size)






    
        

App()