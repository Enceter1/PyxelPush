# Import libraries
import pyxel
import pandas as pd
from enum import Enum, IntEnum

# Import custom classes

from world import World



class App:

    # ------Custom classes---------
    # Enum
    class GameScenes(Enum):           
        MAIN_MENU = 1
        SELECT_MENU = 2
        MAIN = 3

    class MoveDir(Enum):
        UP = 1
        DOWN = 2
        LEFT = 3
        RIGHT = 4

    class SFX(IntEnum):
        MOVE_FAIL = 0
        MOVE_PLAYER = 1
        MOVE_BOX = 2
        BOX_ON_OBJECTIVE = 3

    class Music(IntEnum):
        WIN = 0
        AMBIENCE = 1
        MENU = 2

    # ------Base pyxel func--------
    def __init__(self):
        self.window_height = 368
        self.window_width = 368

        pyxel.init(self.window_width, self.window_height, "Pyxel push")

        pyxel.load("resources/main_game.pyxres")

        # -------Objects------
        self.world = World()
        self.level_total = self.world.get_total_level()
        
        # -------Variables-------
        # --Game--
       
        self.current_scene = self.GameScenes

        # --Level--
        self.level_index : int = 0
        self.level_layout : pd.DataFrame
        self.running_level_layout : pd.DataFrame
        self.level_meta : pd.Series
        self.is_level_won = False
        # Where we start drawing the level
        self.x_start : int = 100
        self.y_start: int = 100

        # --Player--
        self.can_move: bool = False

        self.moves_number : int = 0

        self.move_dir_cell = {
            self.MoveDir.UP : (-1, 0),
            self.MoveDir.DOWN : (1, 0),
            self.MoveDir.LEFT : (0, -1),
            self.MoveDir.RIGHT : (0, 1),
        }

        # --Ressources--
        
        # --Visual--
        # "#" = wall, "_" = floor, "." = objective, "$" = box, "*" = box on objective, "@" = player, "+" = player on objective
        self.level_char_tileset = {
            "#" : (16, 0),
            "_": (0, 32),
            ".": (0, 16),
            "$": (32, 0),
            "*": (48, 0),
            "@": (32,16),
            "+": (16, 16)

        }

        self.tilemaps = {
            "MAIN_BACKGROUND" : 0
        }

        # --UI--
        self.font_grape_soda = pyxel.Font("resources/fonts/GrapeSoda.ttf", 32)
        self.font_grape_soda_small = pyxel.Font("resources/fonts/GrapeSoda.ttf", 22)
        self.font_grape_soda_vsmall = pyxel.Font("resources/fonts/GrapeSoda.ttf", 16)
        self.font_digital_disco = pyxel.Font("resources/fonts/DigitalDisco-Thin.ttf", 16)


        
        self.select_menu_init()

        pyxel.run(self.update, self.draw)

    def update(self):
        match self.current_scene:

            case self.GameScenes.MAIN_MENU:
                pass

            case self.GameScenes.SELECT_MENU:
                self.select_menu_loop()

            case self.GameScenes.MAIN :

                if pyxel.btnp(pyxel.KEY_SPACE):
                    self.select_menu_init()
                    self.current_scene = self.GameScenes.SELECT_MENU

                if self.is_level_won:

                    if pyxel.btnp(pyxel.KEY_SPACE) or pyxel.btnp(pyxel.KEY_E) or pyxel.btnp(pyxel.KEY_RETURN):
                        if self.level_index + 1 < self.level_total :
                            self.level_index += 1
                            self.main_init()
                            self.level_init(self.level_index)

                    return

                if not self.can_move:
                    return

                if pyxel.btnp(pyxel.KEY_UP):
                    self.try_move_player(self.MoveDir.UP)

                elif pyxel.btnp(pyxel.KEY_DOWN):
                    self.try_move_player(self.MoveDir.DOWN)

                elif pyxel.btnp(pyxel.KEY_LEFT):
                    self.try_move_player(self.MoveDir.LEFT)

                elif pyxel.btnp(pyxel.KEY_RIGHT):
                    self.try_move_player(self.MoveDir.RIGHT)

    def draw(self):
        pyxel.cls(0)
        self.draw_scene(self.current_scene)

    # ------Custom func-------

    # --Main Game logic--
    def level_init(self, level):
        
        self.level_meta, self.level_layout = self.world.get_level(level)

        self.running_level_layout = self.level_layout.copy()

        print("from level init level_meta : ", self.level_meta)
        print("from level init running level layout: ", self.running_level_layout)

        self.moves_number = 0

        self.is_level_won = False

        self.can_move = True

        



    # Player logic

    def try_move_player(self, dir: MoveDir):

        player_position = None
        

        for rows in range(len(self.running_level_layout)):

            for col in range(len(self.running_level_layout.columns)):

                if str(self.running_level_layout.iloc[rows, col]) == "@" :

                    player_position = (rows, col)
                    break

                elif str(self.running_level_layout.iloc[rows, col]) == "+":
                    
                    player_position = (rows, col)
                    break

            if player_position : break

        if not player_position:
            raise RuntimeError("No player found")

        print("from try_move_player : player_position : ", player_position)


        dir_cell = self.move_dir_cell[dir]

        cell_to_move =  (player_position[0] + dir_cell[0], player_position[1] + dir_cell[1])

        # Movement conditions check

        if str(self.running_level_layout.iloc[cell_to_move]) == "#": # If there is a wall, fail to move
            self.move_fail()

        else :
            # If there is a box, let's check if we can move it
            if str(self.running_level_layout.iloc[cell_to_move]) == "$" or str(self.running_level_layout.iloc[cell_to_move]) == "*": 

                cell_to_move_box =  (player_position[0] + dir_cell[0] * 2, player_position[1] + dir_cell[1] * 2)

                if str(self.running_level_layout.iloc[cell_to_move_box]) == "#" or str(self.running_level_layout.iloc[cell_to_move_box]) == "$" or str(self.running_level_layout.iloc[cell_to_move_box]) == "*":
                    self.move_fail()

                else :
                    pyxel.play(0, self.SFX.MOVE_BOX)
                    self.move_box(cell_to_move, cell_to_move_box)
                    self.move_player(player_position, cell_to_move)

            else :
                self.move_player(player_position, cell_to_move)
                pyxel.play(0, self.SFX.MOVE_PLAYER)

        if self.win_check():
            self.win()



        
    def main_init(self):
        pyxel.stop()
        self.current_scene = self.GameScenes.MAIN
        pyxel.playm(self.Music.AMBIENCE, loop=True)

    def move_box(self, pos, to):

        if str(self.running_level_layout.iloc[pos]) == "*":
            self.running_level_layout.iloc[pos] = "."
        
        else : 
            self.running_level_layout.iloc[pos] = "_"
        
        
        if str(self.running_level_layout.iloc[to]) == ".":

            self.running_level_layout.iloc[to] = "*"
            pyxel.play(1, self.SFX.BOX_ON_OBJECTIVE)
        
        else:
            self.running_level_layout.iloc[to] = "$"




    def move_player(self, pos, to):

        if str(self.running_level_layout.iloc[pos]) == "+":
            self.running_level_layout.iloc[pos] = "."

        else : 
            self.running_level_layout.iloc[pos] = "_"


        if str(self.running_level_layout.iloc[to]) == ".":
            self.running_level_layout.iloc[to] = "+"

        else:
            self.running_level_layout.iloc[to] = "@"

        self.moves_number += 1

        print("from move_player :")
        print(self.running_level_layout)


    def move_fail(self):
        pyxel.play(0, self.SFX.MOVE_FAIL)


    def win_check(self):

        for rows in range(len(self.running_level_layout)):
        
            for col in range(len(self.running_level_layout.columns)):
        
                if str(self.running_level_layout.iloc[rows, col]) == "+" or str(self.running_level_layout.iloc[rows, col]) == ".":
        
                    return False

        return True

    def win(self):
        pyxel.stop()
        self.can_move = False
        self.is_level_won = True
        pyxel.playm(self.Music.WIN)
        
    # SELECT_MENU logic

    def select_menu_init(self):
        pyxel.stop()
        self.current_scene = self.GameScenes.SELECT_MENU
        self.level_init(self.level_index)
        pyxel.playm(self.Music.MENU, loop=True)

    def select_menu_loop(self):

        if pyxel.btnp(pyxel.KEY_LEFT):
            self.level_index = int(pyxel.clamp(self.level_index - 1, 0, self.level_total - 1))
            self.level_init(self.level_index)

        if pyxel.btnp(pyxel.KEY_RIGHT):
                self.level_index = int(pyxel.clamp(self.level_index + 1, 0, self.level_total - 1))
                self.level_init(self.level_index)

        if pyxel.btnp(pyxel.KEY_E) or pyxel.btnp(pyxel.KEY_RETURN):
            self.main_init()
            print("entre dans niveau")



    # --Draw logic--

    def draw_scene(self, scene):
        match scene:

            case self.GameScenes.MAIN_MENU:
                pass

            case self.GameScenes.SELECT_MENU:
                self.draw_select_menu()


            case self.GameScenes.MAIN:
                self.draw_main()
    
    # -- Select menu --

    def draw_select_menu(self):

        pyxel.cls(pyxel.COLOR_WHITE)
        self.draw_map()

        pyxel.text(100, 20, "CHOOSE LEVEL", pyxel.COLOR_BLACK, self.font_grape_soda)
        level_str = "LEVEL " + str(self.level_index + 1)
        pyxel.text(134, 60, level_str, pyxel.COLOR_BLACK, self.font_grape_soda)

        commands_str = "Arrow keys : change level, 'E' : enter"
        pyxel.text(70, self.window_height -25, commands_str, pyxel.COLOR_BLACK, self.font_grape_soda_vsmall)

    # -- Main --
    def draw_main(self):
        
        # Draw background
        pyxel.bltm(0,0, self.tilemaps["MAIN_BACKGROUND"], 0, 0, self.window_width, self.window_height, scale=2)

        

        self.draw_map()
        self.draw_ui_main()


    def draw_map(self):
        
        sprite_size = 16

        x_start = int((self.window_width/2) - (len(self.running_level_layout.columns)*8))
        y_start = pyxel.clamp(int((self.window_height/1.5) - (len(self.running_level_layout)* 12)), 100, 800)

        for rows in range(len(self.running_level_layout)):

            for col in range(len(self.running_level_layout.columns)):

                if str(self.running_level_layout.iloc[rows, col]) in self.level_char_tileset:
                    u, v = self.level_char_tileset[str(self.running_level_layout.iloc[rows, col])]
                    pyxel.blt(x_start + col * sprite_size, y_start + rows * sprite_size, 0, u, v, sprite_size, sprite_size)

    def draw_ui_main(self):

        level_str = "LEVEL " + str(self.level_index + 1)
        pyxel.text(138, 20, level_str, pyxel.COLOR_WHITE, self.font_grape_soda)

        commands_str = "Arrow keys : move, 'SPACE' : switch level, 'E' : continue"
        pyxel.rect(0, self.window_height -30, self.window_width, 50, pyxel.COLOR_WHITE)
        pyxel.text(10, self.window_height -25, commands_str, pyxel.COLOR_BLACK, self.font_grape_soda_vsmall)

        if self.is_level_won:

            won_description = "Moves : " + str(self.moves_number)
            pyxel.rect(0, 130, self.window_width, 100, pyxel.COLOR_WHITE)
            pyxel.text(120, 140, "YOU WON !", pyxel.COLOR_BLACK, self.font_grape_soda)
            pyxel.text(140, 190, won_description, pyxel.COLOR_BLACK, self.font_grape_soda_small)




    
        

App()