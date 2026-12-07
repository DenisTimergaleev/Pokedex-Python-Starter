import json
pokedex = open("./pokedex.json", encoding="utf8")
data = json.load(pokedex)
moves = open("./moves.json",encoding="utf8")
data2 = json.load(moves)

language = input("What language do you want to print,english, french, japanese, chinese")

def pokemon_searcher():
        type = input("What type of pokemon would you like to find?").capitalize()
        for pokemon in data:
            if type in pokemon["type"]:
                print(pokemon["name"][language])
            elif type != pokemon["type"]:
                poketype = 1   
        if poketype == 1:
            print("unavailble")
pokemon_searcher()

def pokemon_finder():
    found_name = False
    while found_name == False:
        search = input("enter the name of the pokemon your searching for").lower()
        for pokemon in data:
            if search in pokemon["name"]["english"].lower():
                print (pokemon["name"]["english"])
                found_name = True
        if found_name == False:
            print("no pokemon availble please try again")
pokemon_finder()

def pokemon_moves():
    found_pokemon = False
    while found_pokemon == False:
        moves = input("enter a pokemons name to see its moves").lower()
        for pokemon in data:
            if pokemon["name"]["english"].lower() == moves:
                found_pokemon = True
            if found_pokemon == False:
                print("please try again")

    found_move = False
    while found_move == False:
        for move in data2:
         if move["type"] in pokemon ["type"]:
                print(f"{move["ename"]} ({move["type"]})-power: {move["power"]},accuracy: {move['accuracy']}, PP: {move['pp']}")
        found_move = True
        if found_move == False:
                print("No pokemon found for that name please try again")
pokemon_moves()
            














    # Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.

# Add a language choice feature and print the pokemons name based on the user input

# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that type inform the user

#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. Make the user aware if no pokemon was found. 
#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!