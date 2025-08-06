player_list = []
alphabet = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U",
            "V", "W", "X", "Y", "Z"]


class Player:
    def __init__(self, name, starting_pos_x, starting_pos_y):
        self.name = name
        self.head_pos_x = starting_pos_x
        self.head_pos_y = starting_pos_y
        self.dead = False
        self.length = 1

        match len(player_list):
            # Sätter olika body_sign beroende på vilken player det är, om det är player nr 3 så får den t.ex "-"
            case 0:
                self.body_sign = "*"
            case 1:
                self.body_sign = "+"
            case 2:
                self.body_sign = "-"
            case 3:
                self.body_sign = "x"
            case 4:
                self.body_sign = "o"
        player_list.append(self)  # Lägger till spelaren i player_list.


class AI (Player):
    def determine_direction(self, game_board):
        current_x = self.head_pos_x
        current_y = self.head_pos_y
        empty_space = {"north": 0, "east": 0, "south": 0, "west": 0}
        # En dict för att hålla koll på mängden space åt varje håll.
        check_count = 1

        """Följande 4 while loopar kollar hur många tomma tiles det finns åt varje håll."""

        while current_y - check_count > 0:  # Kollar north.

            if not game_board.tiles[current_y - check_count][current_x].is_filled:
                check_count += 1
                empty_space["north"] += 1
            else:
                break
        check_count = 1

        while current_x + check_count < len(game_board.tiles[0]):  # Kollar east.
            if not game_board.tiles[current_y][current_x + check_count].is_filled:
                check_count += 1
                empty_space["east"] += 1
            else:
                break
        check_count = 1

        while current_y + check_count < len(game_board.tiles): # Kollar south.
            if not game_board.tiles[current_y + check_count][ current_x].is_filled:
                check_count += 1
                empty_space["south"] += 1
            else:
                break
        check_count = 1

        while current_x - check_count > 0:  # Kollar west.
            if not game_board.tiles[current_y][current_x - check_count].is_filled:
                check_count += 1
                empty_space["west"] += 1
            else:
                break

        most_empty_space = 0
        most_empty_space_direction = ""
        for key in empty_space:
            if empty_space[key] > most_empty_space:
                """Om empty_space[key] = most_empty_space vill jag att min AI ska ha en prioriteringsordning.
                Utan att lägga till någonting kommer denna ordning vara 1. north, 2. east, 3. south, 4. west
                Pga ordningen av keys i empty_space."""
                most_empty_space_direction = key
                most_empty_space = empty_space[key]

        return most_empty_space_direction


class Tile:
    def __init__(self):
        self.is_filled = False
        """self.is_filled_head = False Vill eventuellt att ormens huvud ska ha ett 
        lite annorlunda sign från resten av kroppen."""
        self.filled_sign = " "

    def __str__(self):
        return self.filled_sign

    def check_tile(self):
        return self.is_filled


class Board:
    def __init__(self, width, height):  # Skapar en nested list som kommer blir rader och kolumner av Tile-objekt sen.
        self.tiles = []
        self.tiles.append([])
        self.tiles[0].append(" ")
        """OBS: När man försöker nå en tile kommer man få 
        skriva koord (y,x) istället för (x,y) då det är så list-index fungerar."""

        for i in range(1, width + 1):  # Fyller den första inre listan med bokstäver, en bokstav per kolumn i spelet.
            self.tiles[0].append(alphabet[i - 1])

        for i in range(1, height + 1):
            """Skapar en ny inre lista och fyller det första elementet med en siffra.
                Helt enkelt för att numrera raderna."""
            self.tiles.append([])
            self.tiles[i].append(i)

            for j in range(1, width + 1):  # Skapar ett nytt Tile objekt för varje resterande element i listan.
                default_tile = Tile()
                self.tiles[i].append(default_tile)


    def __str__(self):
        board_print = ""
        for i in range(0, len(self.tiles[0])):
            board_print += self.tiles[0][i] + "  "  # Skriver en rad med varje kolumns bokstav.
        for i in range(1, len(self.tiles)):  # börjar på 1 då vi vill skippa raden med bokstäver.
            board_print += "\n"
            for j in range(0, len(self.tiles[i])):
                if j == 0 and i > 9:
                    """Enda anledningen till detta if är för att allt ska 
                    line:a upp fint när det printas, det är därför det är olika antal mellanrum."""
                    # Ett färre mellanslag för att det ska line:a upp fint med tal > 9
                    board_print += str(self.tiles[i][j]) + " "
                else:
                    board_print += str(self.tiles[i][j]) + "  "

        return board_print


def get_int_input(prompt_string):  # Samma som den vi har använt innan.
    done = False
    while not done:
        try:
            input_int = int(input(prompt_string))
            done = True
        except ValueError:
            print("Answer with an integer!")
        except Exception:
            print("Answer with an integer!")  # Ifall ngt annat fel uppstår.
    return input_int


def get_int_span_check(prompt_string, lower_limit, upper_limit):
    """Skapade denna då jag behövde undersöka så många intervall inom new_game()"""
    done = False
    while not done:  # Loppar tillsatt input ligger inom intervall.
        int_check = get_int_input(prompt_string)  # Kollar så att det är en integer som har input:ats.
        if int_check < lower_limit or int_check > upper_limit:  # Sker ifall input är utanför intervallet.
            print("Input is outside of the given span!")
        else:
            done = True
    return int_check


def refresh_board(game_board):
    """#Tyckte det var snyggare såhär men egentligen kan man bara skriva
        print(game_board) i koden istället"""
    print(game_board)


def grow(growth_amount, growth_direction, current_player, game_board):
    try:  # Try då jag vill att spelaren ska dö om IndexError sker.
        current_x = current_player.head_pos_x
        current_y = current_player.head_pos_y
        match growth_direction:  # Varje case fungerar ungefär likadant så kommer mest kommentera det första.
            case "north":
                for i in range(1, growth_amount + 1):  # +1 då range inte tar med det sista talet.
                    # Loopar igenom detta för varje Tile som spelaren försöker växa på.
                    if current_y - i > 0:  # Om den tile man försöker nå ligger inom brädet.
                        if not game_board.tiles[current_y - i][current_x].is_filled:  # Om tilen inte redan är fylld.
                            game_board.tiles[current_y - i][current_x].is_filled = True  # Fyller tile.
                            game_board.tiles[current_y - i][current_x].filled_sign = current_player.body_sign
                            """Sätter det fyllda signet till spelarens sign så att det syns när brädet printas."""

                            current_player.head_pos_y = current_y - i  # Flyttar spelaren huvud till den nya tilen.
                            current_player.length += 1
                        else:
                            current_player.dead = True
                            break
                    else:  # Om spelaren försöker växa utanför brädet så dör den.
                        current_player.dead = True
                        break
            case "east":  # Här kan IndexError ske, då dör spelaren.
                for i in range(1, growth_amount + 1):  # +1 då range inte tar med det sista talet.

                    if not game_board.tiles[current_y][current_x + i].is_filled:
                        game_board.tiles[current_y][current_x + i].is_filled = True
                        game_board.tiles[current_y][current_x + i].filled_sign = current_player.body_sign
                        current_player.head_pos_x = current_x + i
                        current_player.length += 1
                    else:
                        current_player.dead = True
                        break

            case "south":  # Här kan IndexError ske, då dör spelaren.
                for i in range(1, growth_amount + 1):  # +1 då range inte tar med det sista talet.
                    if not game_board.tiles[current_y + i][current_x].is_filled:
                        game_board.tiles[current_y + i][current_x].is_filled = True
                        game_board.tiles[current_y + i][current_x].filled_sign = current_player.body_sign
                        current_player.head_pos_y = current_y + i  # Uppdaterar spelarens position.
                        current_player.length += 1
                    else:
                        current_player.dead = True
                        break

            case "west":
                for i in range(1, growth_amount + 1):  # +1 då range inte tar med det sista talet.
                    if current_x - i > 0:
                        if not game_board.tiles[current_y][current_x - i].is_filled:
                            game_board.tiles[current_y][current_x - i].is_filled = True
                            game_board.tiles[current_y][current_x - i].filled_sign = current_player.body_sign
                            current_player.head_pos_x = current_x - i
                            current_player.length += 1
                        else:
                            current_player.dead = True
                            break
                    else:
                        current_player.dead = True
                        break

    except IndexError:  # För south och east
        current_player.dead = True

    finally:
        return current_player  # Returnerar current_player objektet.


def execute_round(game_board, current_player):
    print("\n---------------------------------------------\n")
    refresh_board(game_board)

    from random import randrange
    growth_distance = randrange(1, 4)  # Slumpar fram hur långt spelaren kan växa.
    if type(current_player) == Player:  # Om current_player är ett Player-objekt sker detta.

        direction = get_int_span_check("\nCurrent player: " + current_player.name + "\nGrowth distance: " +
                                       str(growth_distance) + " tiles\nPlayer sign: " + current_player.body_sign + "\n\n " +
                                       "\n\nWhat do you want to do?(Input 1-4):\n\t1. Grow north\n\t2. Grow east\n\t" +
                                       "3. Grow south\n\t4. Grow west\nChoice(1-4): ", 1, 4)

        match direction:
            case 1:
                direction = "north"
            case 2:
                direction = "east"
            case 3:
                direction = "south"
            case 4:
                direction = "west"

    elif type(current_player) == AI:  # Om current_player är ett AI-objekt sker detta.
        direction = current_player.determine_direction(game_board)
        print("\nGrowth distance: " + str(growth_distance) + " tile(s)")  # Så att spelaren kan se hur långt datorn växte.

    # Kallar grow functionen med spelarens input.
    current_player = grow(growth_distance, direction, current_player, game_board)
    return current_player  # Returnerar objektet.


def end_game(game_board, dead_player_index):
    results = str(game_board) + "\n\nResults:\n"  # Skapar en results string för att visa resultat.

    loser = player_list.pop(dead_player_index)
    """Vi vill att den som dog ska stå som förlorare, medans resultatet 
    för resten av spelarna avgörs av hur långa de blev."""
    results += "Loser: " + loser.name + " (" + loser.body_sign + ")\n\nPlayer lengths:\n"

    longest_player = ""
    longest_length = 0

    # Skriver ut spelarna och deras längder, undersöker vilken spelare som blev längst.
    for i in range(0, len(player_list)):
        results += str(i + 1) + ". " + player_list[i].name + " (" + \
                   player_list[i].body_sign + "), Length: " + str(player_list[i].length) + " tile(s)\n"

        if longest_length < player_list[i].length:
            longest_player = player_list[i].name
            longest_length = player_list[i].length
        elif longest_length == player_list[i].length:  # Vill möjliggöra delad första plats om spelarnas längder är lika
            longest_player += " and " + player_list[i].name

    results += "\nWinner(s): " + longest_player + ", CONGRATULATIONS!"

    print("\n------------------------------------\n" + results)

    # Printar spelets inställningar som board_width och board_height samt spelets resultat.
    print_to_file = "\n--------------------------------\nBoard width: " + str(len(game_board.tiles[0]) - 1) + \
                    "\nBoard height: " + str(len(game_board.tiles) - 1) + "\n\n" + results + "\n\n\n\n"

    fobj = open("Game History.csv", "a")  # a för append.
    fobj.write(print_to_file)
    fobj.close()
    return


def create_player(i, game_board, board_width, board_height):
    print("\nPlayer " + str(i) + ": ")
    name = input("Name: ")

    done_outer = False
    while not done_outer:
        done_inner = False
        while not done_inner:
            head_pos_x = input("Start-column:(A-" + str(game_board.tiles[0][-1] + "): "))
            """index -1 ger det sista elementet i listan. Den sista bokstaven är olika beroende på spelplanens storlek, 
            det är därför vi måste ta den sista i listan."""
            head_pos_x = head_pos_x.upper()  # Ifall spelaren skriver en gemen.

            for letter in game_board.tiles[0]:  # Undersöker ifall det finns en kolumn med den input:ade bokstaven.
                if head_pos_x == letter:
                    head_pos_x = game_board.tiles[0].index(letter)
                    # Ger vilket index kolumnen har då Player.head_pos_x ska vara en int.
                    done_inner = True

            if not done_inner:  # Ifall bokstaven inte finns i listan.
                print("Input is outside of the given span!")

        head_pos_y = get_int_span_check("Start-row(1-" + str(board_width) + "): ", 1, board_height)

        if not game_board.tiles[head_pos_y][head_pos_x].is_filled:  # Om den önskade Tile:en är tom.
            done_outer = True
            temp_player = Player(name, head_pos_x, head_pos_y)  # Skapar ett player-objekt
            game_board.tiles[head_pos_y][head_pos_x].is_filled = True  # fyller Tile:en
            game_board.tiles[head_pos_y][head_pos_x].filled_sign = temp_player.body_sign
            # Sätter det fyllda signet till spelarens sign.

        else:
            print("That tile is already taken!")  # Då loopar det om från början och så får man skriva in en ny Tile.


def create_game(antal_spelare):
    board_width = get_int_span_check("Width of play area(5-25): ", 5, 25)
    board_height = get_int_span_check("Height of play area(5-25): ", 5, 25)
    game_board = Board(board_width, board_height)
    refresh_board(game_board)

    for i in range(1, antal_spelare + 1):  # Skapar så många spelare som man valde att ha.
        create_player(i, game_board, board_width, board_height)
        print(game_board)

    return game_board

def game_loop(game_board):
    done = False
    i = 0
    while not done:  # loopar tills en spelare dör. Det är i denna loop som spelet egentligen utspelar sig.
        player_list[i] = execute_round(game_board, player_list[i])
        if player_list[i].dead:
            end_game(game_board, i)  # i blir den förlorade spelarens index.
            break

        i += 1  # Använder i för att se till att alla spelare får spela.
        if i >= len(player_list):
            i = 0

    return


def run_game():
    print("Welcome to Hungry Vipers!")

    ai_or_player = get_int_span_check("Play against 1. Humans, 2. Computer\nChoice(1-2): ", 1, 2)
    match ai_or_player:
        case 1:  # Om det inte ska vara någon AI så vill jag skapa så många spelare som de input:ar.
            antal_spelare = get_int_span_check("Number of players(1-5): ", 1, 5)
            game_board = create_game(antal_spelare)

        case 2:  # Här vill jag bara skapa en spelare, står ingenting om flera spelare i uppgiften.

            game_board = create_game(1)  # Endast en spelare.
            done = False
            from random import randrange
            while not done:
                random_column = randrange(1, len(game_board.tiles[0]))  # Slumpar fram datorns startposition.
                random_row = randrange(1, len(game_board.tiles))
                # Så att datorn inte kan välja samma startposition:
                if player_list[0].head_pos_x != random_column or player_list[0].head_pos_y != random_row:
                    done = True


            temp_player = AI("Computron", random_column, random_row)  # Computron är en referens till The Office:)
            game_board.tiles[random_row][random_column].is_filled = True  # Fyller tile:en.
            game_board.tiles[random_row][random_column].filled_sign = temp_player.body_sign

            refresh_board(game_board)

    game_loop(game_board)


run_game()
