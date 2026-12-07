import pandas as pd
from pathlib import Path

class World():

    def __init__(self):

        
        self.level_list = []

        level_dir = Path('levels')

        # Automatically add levels to the list
        for file in level_dir.iterdir():
            if file.is_file() and file.suffix.lower == ".txt" :
                self.level_list.append(file)


    def get_level(self, index: int):

        level_data = pd.read_csv(self.level_list[index], header=None)

        win_con = level_data.iloc[0, 0]

        world = []

        for rows in range(1, len(level_data)):

            row = ""

            for columns in range(len(level_data.columns)) :
                
                if pd.isna(level_data.iloc[rows, columns]):
                    pass
                    

        


        