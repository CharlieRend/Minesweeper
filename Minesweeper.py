from threading import *     # Keeps the game window running
from tkinter import *       # Allows a grid based UI
from random import *        # RNG library
from time import *          # For delays
ttt = Tk()

# Create the class functions for every tile in the game
class square:
    def __init__(self, x, y, value, h_value, clicked, flagged):
        self.x = x              # Column
        self.y = y              # Row
        self.value = value      # Display on the square or how many bombs are adjacent (inc. diagonals)
        self.h_value = h_value  # Whether it is a mine or not
        self.clicked = clicked  # Determines if the square is resolved
        self.flagged = flagged  # Temporary lock to mark possible mines
    def click(self):
        """
        Function to be called when interacting with an unflagged tile
        """
        global box          # Tile size
        global bombs        # How many bombs are on the grid
        global cleared      # How many tiles are discovered
        global z            # Grid of tiles 2d array
        global flagging     # Flag toggle mode boolean
        global first_click  # Grace period

        # First click is gauranteed not to be a mine, along with all 8 adjacent tiles
        if first_click == True:
            first_click = False
            self.clicked = False
            self.h_value = '0'
            # For each tile it checks it isn't off the grid before clearing the tile
            # wall has no function other to say it cannot use that tile
            for r in range(2):
                if -1 < (self.y)+1-(2*r) < size and z[self.x][(self.y)+1-(2*r)].h_value == 'x':
                    z[self.x][(self.y)+1-(2*r)].h_value = '0'
                    bombs -= 1
                else:
                    wall = True
            for r in range(2):
                if -1 < ((self.x)+1)-(2*r) < size and z[((self.x)+1)-(2*r)][self.y].h_value == 'x':
                    z[((self.x)+1)-(2*r)][self.y].h_value = '0'
                    bombs -= 1
                else:
                    wall = True
            for r in range(2):
                if -1 < ((self.y)+1)-(2*r) < size and -1 < ((self.x)+1) < size and z[((self.x)+1)][((self.y)+1)-(2*r)].h_value == 'x':
                    z[((self.x)+1)][((self.y)+1)-(2*r)].h_value = '0'
                    bombs -= 1
                else:
                    wall = True
            for r in range(2):
                if -1 < ((self.y)+1)-(2*r) < size and -1 < ((self.x)-1) < size and z[((self.x)-1)][((self.y)+1)-(2*r)].h_value == 'x':
                    z[((self.x)-1)][((self.y)+1)-(2*r)].h_value = '0'
                    bombs -= 1
                else:
                    wall = True

        # Check if it has already been clicked and if flag toggle is on
        if self.clicked == False:
            
            # Flag toggle on
            if flagging == True:
                # Change tile to normal if already flagged
                if self.flagged == True:
                    self.flagged = False
                    s = Button(ttt, text=(self.value), width=box, height=(box//2), bg='#007A00', command=z[self.x][self.y].click)
                    s.grid(column = (self.x), row = (self.y))
                # Change tile yellow with "f" inside if not flagged
                else:
                    self.flagged = True
                    s = Button(ttt, text='f', width=box, height=(box//2), bg='#ffbf00', command=z[self.x][self.y].click)
                    s.grid(column = (self.x), row = (self.y))
                    
            # Flag toggle off
            else:
                # Flag check
                if self.flagged == True:
                    print('You sure you want to step on a tile you marked as a mine?')
                else:
                    self.clicked = True
                    # Mine check
                    if self.h_value == 'x':
                        explode()           # Leads to game over
                        
                    # No mine, find amount of adjacent mines to display
                    else:
                        cleared += 1
                        self.check_mines()
                        s = Button(ttt, text=(self.value), width=box, height=(box//2), bg='#FFFFFF')
                        s.grid(column = (self.x), row = (self.y))

                        # If no mines are found, will auto clear adjacent tiles
                        if self.value == '':
                            for r in range(2):
                                if -1 < (self.y)+1-(2*r) < size:
                                    z[self.x][(self.y)+1-(2*r)].click()
                                else:
                                    wall = True
                            for r in range(2):
                                if -1 < ((self.x)+1)-(2*r) < size:
                                    z[((self.x)+1)-(2*r)][self.y].click()
                                else:
                                    wall = True
                            for r in range(2):
                                if -1 < ((self.y)+1)-(2*r) < size and -1 < ((self.x)+1) < size:
                                    z[((self.x)+1)][((self.y)+1)-(2*r)].click()
                                else:
                                    wall = True
                            for r in range(2):
                                if -1 < ((self.y)+1)-(2*r) < size and -1 < ((self.x)-1) < size:
                                    z[((self.x)-1)][((self.y)+1)-(2*r)].click()
                                else:
                                    wall = True

                        # Win condition, all non bomb tiles cleared
                        if cleared == 81 - bombs:
                            path_paved()            #Leads to win
    def loop(self):
        """
        Function to help initialise each box on the screen
        """
        global z
        global box
        s = Button(ttt, text=(self.value), width=box, height=(box//2), bg='#007A00', command=z[self.x][self.y].click)
        s.grid(column = (self.x), row = (self.y))
    def check_mines(self):
        """
        Counts how many mines are in the 8 adjacent tiles
        """
        global z    # Contains all square objects
        count = 0   # Variable to count bombs with
        # Above and below
        for r in range(2):
            if -1 < (self.y)+1-(2*r) < size:
                if z[self.x][(self.y)+1-(2*r)].h_value == 'x':
                    count +=1
            else:
                wall = True
        # Right and left
        for r in range(2):
            if -1 < ((self.x)+1)-(2*r) < size:
                if z[((self.x)+1)-(2*r)][self.y].h_value == 'x':
                    count +=1
            else:
                wall = True
        # Top right and bottom right
        for r in range(2):
            if -1 < ((self.y)+1)-(2*r) < size and -1 < ((self.x)+1) < size:
                if z[((self.x)+1)][((self.y)+1)-(2*r)].h_value == 'x':
                    count += 1
            else:
                wall = True
        # Top left and bottom left
        for r in range(2):
            if -1 < ((self.y)+1)-(2*r) < size and -1 < ((self.x)-1) < size:
                if z[((self.x)-1)][((self.y)+1)-(2*r)].h_value == 'x':
                    count +=1
            else:
                wall = True
        # No display if there are no adjacent bombs
        if count == 0:
            self.value = ''
        else:
            self.value = str(count)
        

def make_username():
    global username
    global h
    # Carry over previous username if defined
    try:
        ttt.title(username+'\'s Minesweeper')
    except:
        # Create a username
        try:
            ttt.title('Username input')
            username = ""
            while len(username) < 1 or len(username) > 16 or (False in [c.lower() in [chr(username) for username in range(32, 123)] for c in username]) == True:
                username = input("Please enter your preferred name between 1 and 16 characters: ")
            print(username, "successfully entered as username!")
            ttt.title(username+'\'s Minesweeper')
            h = ''
            h_valid = False
            
            # Difficulty select
            while h_valid == False:
                h = input("Would you like to play normal (9x9 - 11x11) or glitchy (12x12 and beyond!)? (1/2): ")
                if h.isdigit() == True:
                    if int(h) == 1:
                        print(">Normal difficulty selected...")
                        h_valid = True
                        h = int(h)
                        
                    # Large amount of tiles is unstable
                    elif int(h) == 2:
                        print(">Glitchy difficulty selected...")
                        h_valid = True
                        h = int(h)
                        
        # If the game window was closed before start, displays an error and quits
        except:
            print("\nGame window closed, error starting game...")
            time.sleep(0.5)
            quit()

def make_grid():
    """
    Initialises the grid and generates bombs
    """
    global h
    global size
    global z
    global bombs
    global cleared
    global box
    size = ''
    size_valid = False
    # User chooses the size of the grid, continuing from the difficulty select in make_username
    while size_valid == False:
        if h == 1:
            size = input('\nEnter the side length of your grid, must be between 9 and 11: ')
            if size.isdigit() == True:
                if 12 > int(size) > 8:
                    size_valid = True
                    print('Size of {size}x{size} is valid, enjoy the game!\n')
        elif h == 2:
            size = input('\nEnter the side length of your grid, must be at least 12: ')
            if size.isdigit() == True:
                if int(size) > 11:
                    size_valid = True
                    print(f'Size of {size}x{size} is valid, enjoy the game!\n')
    size = int(size)
    box = 10
    # For larger grids, the tile size will shrink to fit
    if size > 11:
        box = 10//(2**(size//12))
    cleared = 0
    # Resets the array containing all tiles
    z = []
    for x in range(size):
        z.append([])
        for y in range(size):
            # Nested loop to fill all rows and columns with blank squares
            z[x].append(square(x,y,'', '0', False, False))
    bombs = 0
    # c is the chance of an independant tile being safe
    if size > 30:
        c = 70
    else:
        c = 100 - size
    # There must be less bombs than a sixth of the total tiles
    # Loop resets if there are too many bombs
    while bombs < ((size**2)//6):
        bombs = 0
        for x in z:
            for y in x:
                # 'x' for bomb, '0' for safe
                if randint(1, 100) > c and bombs < ((size**2)//4):
                    bombs += 1
                    y.h_value = 'x'
                else:
                    y.h_value = '0'
    for x in z:
        for y in x:
            # loop() activates the display for each square
            y.loop()

def explode():
    """
    Triggers when a mine is clicked
    """
    global size
    global box
    global username
    global leave
    print('\nUnfortunately '+username+" was killed in a mine explosion, they will forever be remembered...")
    sleep(0.2)
    # Causes all tiles to show a game over message
    lose_buttons = [Button(ttt, text='Boom!', width=box, height=(box//2), command=lose) for x in range(size**2)]
    for x in range(size):
        for y in range(size):
            lose_buttons[(size*x)+y].grid(column=x, row=y)
    leave = True

def lose():
    """
    Game over tiles are clickable and will create a new window
    """
    Trash=Tk()
    Trash.title('Trash')
    n = randint(10, 40)
    if randint(0,3) == 1:
        lose_button = Button(Trash, text='Boooom!', width=20, height=5)
        lose_button.pack()
    else:
        msg = 'Boo'+n*'o'+'m!'
        lose_button = Button(Trash, text=msg, width=(10+n), height=10)
        lose_button.pack()

def path_paved():
    """
    Triggers when all safe tiles are cleared
    """
    global size
    global box
    global z
    global username
    global leave
    print('\nCongratulations '+username+', you\'ve marked all safe tiles!')
    sleep(5)
    # Causes all tiles to display a victory message after a short delay
    win_buttons = [Button(ttt, text='You win! <3', width=box, height=(box//2), command=win) for x in range(size**2)]
    for x in range(size):
        for y in range(size):
            win_buttons[(size*x)+y].grid(column=x, row=y)
    leave = True

def win():
    """
    Win buttons are clickable and will create a new window
    """
    Winner=Tk()
    Winner.title('Winner winner!')
    n = randint(1, 30)
    if randint(0,3) == 1:
        win_button = Button(Winner, text=('Woop '*n), width=((n*5)+5), height=10)
        win_button.pack()
    else:
        win_button = Button(Winner, text='Hooray!', width=15, height=10)
        win_button.pack()

def flag_toggle(f):
    """
    Displays a message in the shell when flag mode is toggled
    """
    global flagging
    if flagging != True:
        flagging = True
        print('>Flag mode on...')
    else:
        flagging = False
        print('>Flag mode off...')
    
def main():
    """
    First function to be called
    """
    try:
        global username
        global size
        global flagging
        global first_click
        global leave
        leave = False
        # Flagging defaults to False and must be toggled in game
        flagging = False
        first_click = True
        make_username()
        make_grid()
        frame = Frame(ttt)
        # pressing the f key will toggle flag mode
        frame.bind("<f>", flag_toggle)
        frame.grid(column = size, row = size)
        frame.focus_set()
        print('>Flag mode is currently off, press f to toggle...')
        global result
        # Causes the function to stay running until a win/loss condition causes leave to change
        while leave == False:
            p = 1
    finally:
        Leaderboard()
        # Adds the option to play again or to quit
        q = input("f\nHey {username}, hope you enjoyed playing!\nWould you like to play again? (y/n)\n")
        if q.lower() == 'y':
            main()
        else:
            quit()


def Leaderboard():
    global username
    global h
    global bombs
    global cleared
    f = open("Minesweeper_Leaderboard.txt", 'r')
    if f.read() == False:
        print("No leaderboard data found, creating new save data...")
        f.close()
        Headers = "Name, N plays, N wins, N losses, H plays, H wins, H losses"
        f = open("Minesweeper_Leaderboard.txt", 'w')
        f.write(Headers)
        f.close()
    else:
        print("\n\nCurrent leaderboard:\n")
        data = f.read()
        
        

# Loops main as a thread
b = Thread(target=main)
b.start()

# A separate thread as the game window to ensure the buttons are always clickable
a = Thread(target=ttt.mainloop())
a.start()
