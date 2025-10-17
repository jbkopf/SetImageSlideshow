import requests
import time
from tqdm import tqdm
from pathlib import Path

IMAGE_PATH = './'  # You can replace this with whatever path
colors = ["W", "U", "B", "R", "G", "M", "C"]

set_code = input("Enter set code: ")
DFC = []


def get_image(path, uri, name):
    time.sleep(0.1)
    response = requests.get(uri)

    if "//" in name:
        name = name.replace("//", "-")

    # print("Saving card image {}".format(name))
    with open('{}{}.png'.format(path, name), 'wb') as f:
        f.write(response.content)


def get_cards(list, color):
    count = 1
    card_list = []
    for card in tqdm(list, desc=f"Getting {color} card data"):
        time.sleep(0.1)
        id = card['id']
        response = requests.get("https://api.scryfall.com/cards/{}".format(id))
        card_json = response.json()
        card_list.append(card_json)
        # print("fetching card {}".format(count))
        count += 1

    return card_list


for color in colors:
    set_data = requests.get("https://api.scryfall.com/cards/search?q=set:{}+is:booster+c={}".format(set_code, color))
    json = set_data.json()
    card_data = json['data']

    cards = get_cards(card_data, color)

    path = IMAGE_PATH + "/" + set_code + "/" + color + "/"
    Path(path).mkdir(parents=True, exist_ok=True)
    for card in tqdm(cards, desc=f"Getting {color} card images"):
        if 'card_faces' in card.keys():
            url = card['card_faces']
            DFC.append(card)
            continue

        get_image(path, card['image_uris']['png'], card['name'])

for card in tqdm(DFC, desc="Getting DFC images"):
    path = IMAGE_PATH + "/" + set_code + "/M/"
    fname = card['name'] + " 0front"
    bname = card['name'] + " 1back"
    get_image(path, card['card_faces'][0]['image_uris']['png'], fname)
    get_image(path, card['card_faces'][1]['image_uris']['png'], bname)
