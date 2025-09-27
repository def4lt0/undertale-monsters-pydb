from bs4 import BeautifulSoup as bs
import requests
import os
import numpy as np


# Using requests to use the source site like an API
url = 'https://pcy.ulyssis.be/undertale/monsters'
try:
    response = requests.get(url)


    # Using bs4 to store table data
    soup = bs(response.text, 'html.parser')
    table = soup.find('table')
    rows = table.find_all('tr')
    by_name = {}
    by_id = {}


    # Processing and storing data into a dictionary
    for row in rows:
        cols = row.find_all('td')
        data = [col.get_text(strip = True) for col in cols]

        if data != []:
            id = data[0]
            name = data[1]
            max_hp = int(data[2])

            # Toriel's data can't be casted to int
            if data[1] != 'Toriel':
                attack = int(data[3])
                defense = int(data[4])
            else:
                attack = 6
                defense = 1

            xp_reward = int(data[5])

            # Muffet's gold_reward is stored as 'variable'
            if data[1] != 'Muffet':
                gold_reward = int(data[6])
            else:
                gold_reward = np.nan

            name_data = {
                name : {
                    'id' : id,
                    'max_hp' : max_hp,
                    'attack' : attack,
                    'defense' : defense,
                    'xp_reward' : xp_reward,
                    'gold_reward' : gold_reward
                }
            }
            by_name.update(name_data)

            id_data = {
                id : {
                    'name' : name,
                    'max_hp' : max_hp,
                    'attack' : attack,
                    'defense' : defense,
                    'xp_reward' : xp_reward,
                    'gold_reward' : gold_reward
                }
            }
            by_id.update(id_data)
    
    attributes = ['max_hp', 'attack', 'defense', 'xp_reward', 'gold_reward']


    # Actual console application
    print('\nundertale-monsters-pydb by def4lt0')
    print('A Python console app to query data on monsters from UNDERTALE\n')
    print('* Toriel\'s stats will represent her pacifist stats\n')
    print('Type \'help\' for a list of commands\n')

    while True:
        command = input().strip().lower()

        if command == 'help':
            print('\n----- HELP MENU -----')
            print('clear: Clears the console')
            print('id (id): Displays a monster by their id')
            print('name (name): Displays a monster by their name')
            print('max/min (attribute): Show which monster has the highest/lowest x attribute')
            print('')
            print('---------------------\n')

        elif command == 'clear':
            os.system('cls')
            print('Type \'help\' for a list of commands\n')

        elif command.startswith('id '):
            try:
                id = command.split(maxsplit = 1)[1].strip()
                if id == '':
                    raise
                
                print(f'\n{id}:\n{by_id[id]}\n')
            except:
                print('\nMonster couldn\'t be found\n')

        elif command.startswith('name '):
            try:
                name = command.split(maxsplit = 1)[1].strip().title()
                print(f'\n{name}:\n{by_name[name]}\n')
            except:
                print('\nMonster couldn\'t be found\n')

        elif command.startswith('max '):
            try:
                attr = command.split(maxsplit = 1)[1].strip()
                name, stats = max(by_name.items(), key=lambda item: int(item[1][attr]))
                print(f"\nMonster with highest {attr}: {name} ({stats[attr]})\n")
            except:
                print(f'\nInvalid attribute, attributes are {attributes}\n')

        elif command.startswith('min '):
            try:
                attr = command.split(maxsplit = 1)[1].strip()
                name, stats = min(by_name.items(), key=lambda item: int(item[1][attr]))
                print(f"\nMonster with lowest {attr}: {name} ({stats[attr]})\n")
            except:
                print(f'\nInvalid attribute, attributes are {attributes}\n')
                

        else:
            print('\nInvalid command\n')
            

except Exception as e:
    print(f'\nError: {e}\n')