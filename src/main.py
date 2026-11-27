from pathlib import Path
from textwrap import indent

import googleapiclient.discovery

from api import YtApiHandler, ApiClient
import json

import dotenv
import os

def get_keys(items):
    for key,value in items:
        print(key)
        if len(value) >= 1: return
        get_keys(value.items())

if __name__ == "__main__":
    # handler = YtApiHandler()
    # my_channel = handler.get_my_channel()
    # channel = handler.get_channel("UCvPGx8qh8AkrFZW06tESvaA")
    # pl = handler.get_my_playlists()
    #
    # print(json.dumps(my_channel, sort_keys=True, indent=4))
    # print(json.dumps(channel, sort_keys=True, indent=4))
    # print(json.dumps(pl, sort_keys=True, indent=4))
    #
    # handler.close_client()

    # BASE_DIR = Path(__file__).resolve().parent
    # file = BASE_DIR / "example_json_files" / "subscriptionListResponse.json"
    #
    # with open(file, mode="r", encoding='utf-8') as f:
    #     data = json.load(f)
    #
    # print(json.dumps(data,indent=4))
    # print(data["nextPageToken"])

    # TODO: No todo necesita oauth. Leer docu y ver que hacer con que

    yt_api_handler = YtApiHandler()
    playlist_id="RDzqdekzdlIM8"


    # response = yt_api_handler.get_playlist_items_by_id(playlist_id,False)
    # response = yt_api_handler.get_channel("UC4JX40jDee_tINbkjycV4Sg")
    response = yt_api_handler.get_video_by_id("dXfqS5uLY24")
    print(json.dumps(response,indent=4))

    # data = json.loads(response)
    # data = dict(response).items()
    # print(type(data))
    # print(data.mapping.keys())
    # it = dict(data.mapping.items())
    # for k in it.keys():
    #     print(k)


    #
    # print(response)
    # for item in response["items"]:
    #     print(item["snippet"]["title"])
    #     print(item["snippet"]["resourceId"]["videoId"])
