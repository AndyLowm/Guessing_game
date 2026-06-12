import os
import json

from src.game.game import Game
class Interface:
    def __init__(self, game: Game) -> None:
        self.game = game
        self.playing = True
        self.menu = {
            '1': ('Start New Game', self.new_game),
            '2': ('View Scores', self.view_scores),
            '3': ('Save Game Data', self.save_data),
            '4': ('Load Game Data', self.load_game_data),
            '5': ('Exit', self.exit)
        }

    def start(self):
        """ Starts the cli game interface """
        name = input("Please enter your name: ")
        if name:
            self.game.player = name
            self.game.update_game_data()
        while self.playing:
            self.main_menu()
        return
    
    def exit(self)-> None:
        """ Exits programme """
        print("\nThanks for playing!\n")
        input("Hit enter to exit")
        self.playing = False
        return
    
    def clear_t(self)-> None:
        """ Clears Terminal """
        os.system('cls' if os.name == 'nt' else 'clear')
        return
    
    def main_menu(self)-> None:
        """ Opens the main menu """
        self.clear_t()
        print(f"{'*'*40:^40}\n{'*'*30:<40}\nPlayer: {self.game.player}\n")
        for n, (option, _) in self.menu.items():
            print(f"{n} : {option}")
        
        choice = input("Please choose options 1,2,3 or 4! \n").strip()

        if choice in self.menu:
            _, action = self.menu[choice]
            action()
        else:
            self.handle_invalid_choice()
        return

    def new_game(self):
        """ Create a new game """
        self.game.gen_number()
        res = ''

        while True:
            self.clear_t()
            if res:
                print(f"Wrong! it is {res} than {guess}")

            guess = input("Take a guess: ")
            if self.game.validate_guess(guess):
                guess = int(guess)
                res = self.game.check_guess(guess)
                if res == 'Win':
                    print(f"Congratulations! you found number {self.game.number} in {self.game.count} guesses!")
                    input("Hit enter to continue!")
                    self.game.update_game_data()
                    return
            else:
                print("Enter a valid number!")
                input('Hit enter to try again')

    def view_scores(self)-> None:
        self.clear_t()
        if not self.game.scores:
            print("No games played yet")
            input("Hit enter to return to menu")
            return
        best_score = min(self.game.scores)
        print(f"your game scores are: {' '.join(str(s) for s in self.game.scores)}")
        print(f"\nyour best score is : {best_score}")
        input("Hit enter to return to menu")
        return

    def make_filepath(self, file_name:str="game_data", output_folder:str='src/game_data')->str:
        """ Cleans and return filenpath"""
        base,_ = os.path.splitext(file_name)
        trans_table = str.maketrans({c:'_' for c in ' ,.<>{[()]}'})
        file_name = base.translate(trans_table)
        return os.path.join(output_folder, file_name + '.json')

    def save_data(self)-> None:
        """ Save game data to json file """
        self.clear_t()
        OUTPUT_FOLDER = 'src/game_data'
        if not os.path.exists(OUTPUT_FOLDER):
            os.makedirs(OUTPUT_FOLDER)
        file_name = input("Please enter file name: ").strip()
        file_path = self.make_filepath(file_name, OUTPUT_FOLDER)
        self.game.update_game_data()
        try:
            with open(file_path, 'w') as file:
                json.dump(self.game.game_data,file, indent=4)
                print("\nGame data saved!")
                input("Hit enter to return to menu")
        except Exception as e:
            print(f"\n❌ Failed to save data: {e}")
            input('Hit enter to return to main menu')
            return

    def build_file_menu(self, folder:str)->dict:
        """ Builds a dynamic json file menu """
        valid_files = [file for file in os.listdir(folder) if file.lower().endswith('.json')]
        if not valid_files:
            return {}        
        return {str(n+1):file for n,file in enumerate(valid_files)}

    def load_game_data(self)->None:
        """ Load game data from json file """
        self.clear_t()
        GAME_DATA = 'src/game_data'
        if not os.path.exists(GAME_DATA):
            print("Folder does not exist")
            input("Hit enter to return to menu")
            return
        file_menu_map = self.build_file_menu(GAME_DATA)
        if not file_menu_map:
            print("Folder does not contain any valid files")
            input("Hit enter to return to menu")
            return
        
        print("\n".join( f"{k} : {v}" for k,v in file_menu_map.items()) )
        
        choice= input("Please enter number of chosen file: ")
        if choice in file_menu_map:
            chosen_file = file_menu_map[choice]
            file_path = os.path.join(GAME_DATA, chosen_file)

            try:
                with open(file_path, 'r') as file:
                    loaded_data = json.load(file)

                    self.game.player = loaded_data.get('name', self.game.player)
                    self.game.scores = loaded_data.get('game_history', [])
                    self.game.update_game_data()
                    input(f"Welcome back {self.game.player} hit enter to return to menu")
                    return
            except Exception as e:
                print(f"Error in opening file: {e}")
        else:
            input('Invalid selection, hit enter to return to main menu')
            return

    def handle_invalid_choice(self)-> None:
        print("\nPlease choose a valid option in the menu")
        input("Hit enter to choose again")
        return
if __name__ == "__main__":
    game = Game()
    app = Interface(game)
    app.start()
