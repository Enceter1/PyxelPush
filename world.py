import pandas as pd
from pathlib import Path

class World():

    def __init__(self):

        
        self.level_list = []

        level_dir = Path(__file__).parent / "levels"

        # Automatically add levels to the list
        for file in level_dir.iterdir():
            if file.is_file() and file.suffix.lower() == ".txt" :
                self.level_list.append(file)


    def get_level(self, index: int):

        autorized_chars = ("#", ".", "$", "@")
        level_data = pd.read_csv(self.level_list[index], header=None, dtype=str)

        win_con = int(str(level_data.iloc[0, 0]))
        width = int(str(level_data.iloc[0, 1]))

        level_world = level_data.iloc[1:, :width].copy().reset_index(drop=True).fillna(" ")
        


        # for rows in range(1, len(level_data)):

        #     row = ""

        #     for columns in range(len(level_data.columns)) :

                
        #         if pd.isna(level_data.iloc[rows, columns]):
        #             row += "b"

        #         else: 
        #             char = str(level_data.iloc[rows, columns])

        #             if char in autorized_chars :
        #                 row += char

        #             else :
        #                 raise KeyError("Forbidden character in the level file.")

        #     level_world.append(row)

        return win_con, level_world

world_class = World

world = world_class()

win_con, level_world = world.get_level(0)

print(win_con)
print(level_world)



        