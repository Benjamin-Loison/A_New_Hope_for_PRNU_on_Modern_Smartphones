#!/usr/bin/python3

import json
import os
import urllib.request
from tqdm import tqdm

with open('flickr.json') as f:
    models = json.load(f)

ORIGINAL_SECRET_KEY = 'original secret'

for model in models:
    os.mkdir(model)
    print(f'{model=}')
    softwares = models[model]
    for software in softwares:
        softwareFolder = f'{model}/{software}'
        os.mkdir(softwareFolder)
        print(f'{software=}')
        users = softwares[software]
        for user in users:
            print(f'{user=}')
            userFolder = f'{softwareFolder}/{user}'
            os.mkdir(userFolder)
            photos = users[user]
            for photo in tqdm(photos):
                print(f'{photo=}')
                photoId = photo['photo id']
                if ORIGINAL_SECRET_KEY in photo:
                    filePath = f'{userFolder}/{photoId}.jpg'
                    originalSecret = photo[ORIGINAL_SECRET_KEY]
                    quality = 'o'
                    url = f'https://www.flickr.com/photo_download.gne?id={photoId}&secret={originalSecret}&size={quality}&source=photoPageEngagement'
                    try:
                        urllib.request.urlretrieve(url, filePath)
                    except urllib.error.HTTPError:
                        print(f'{user=} {photo=} error')
