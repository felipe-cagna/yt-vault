from pathlib import Path
from textwrap import indent

import googleapiclient.discovery

from api import YtApiHandler, ApiClient
import json

import dotenv
import os

from daos.daos import VideoDao, SubscriptionDao, VideoCategoryDao
from models.models import ChannelModel, VideoCategoryModel
from persistence.db_connection import DBConnector


def get_keys(items):
    for key, value in items:
        print(key)
        if len(value) >= 1: return
        get_keys(value.items())

def parse_json(json_data):
    if type(json_data) is str:
        return
    for k,v in json_data.items():
        ty = type(v)
        print(f'"{k}"({ty}): ""')
        if ty is dict:
            parse_json(v)
        if ty is list:
            for i in v:
                parse_json(i)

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
    #
    # # TODO: No todo necesita oauth. Leer docu y ver que hacer con que
    # dotenv.load_dotenv()
    # DEVELOPER_KEY = os.getenv("API_KEY")
    #
    # api_service_name = "youtube"
    # api_version = "v3"
    # youtube = googleapiclient.discovery.build(
    #     api_service_name, api_version, developerKey=DEVELOPER_KEY)
    #
    # request = youtube.playlistItems().list(
    #     part="id,snippet,contentDetails,status",
    #     playlistId="RDzqdekzdlIM8"
    # )
    # response = request.execute()
    # # data = json.loads(response)
    # data = dict(response).items()
    #
    # print(type(data))
    # print(data.mapping.keys())
    #
    # it = dict(data.mapping.items())
    #
    # for k in it.keys():
    #     print(k)

    #
    # print(response)
    # for item in response["items"]:
    #     print(item["snippet"]["title"])
    #     print(item["snippet"]["resourceId"]["videoId"])

    # def create_one(model: dict):
    #     values_string = str("?," * len(model.keys())).rstrip(',')
    #     fields = list(model.keys())
    #     field_string = ""
    #     for field in fields:
    #         field_string += field + ","
    #     field_string = field_string.rstrip(',')
    #
    #     print(values_string)
    #     print(list(model.values()))
    #     print(field_string)
    #
    #
    # model1 = {
    #     "etag": "etago",
    #     "channel_id": "alskdj",
    #     "title": "el titelio",
    #     "description": "el decroba",
    #     "custom_url": "https://",
    #     "thumbnail_url": "thumburl",
    #     "thumbnail_pic": "lapic",
    #     "country": "AR",
    #     "subscribers": 350,
    #     "view_count": 1,
    #     "video_count": 35,
    #     "privacy_status": "public",
    #     "branding_keywords": "false"
    # }
    # create_one(model1)

    # DB_NAME = "latabloide"
    #
    # with open("persistence/db_setup.sql", mode="r", encoding='utf-8') as f:
    #     data = f.readlines()
    #
    # for i in data:print(i,end="")
    #
    # script_path = r"persistence/db_setup.sql"
    #
    # conn = DBConnector()
    # conn.__create_table__(script_path)
    #
    # sub_dao = SubscriptionDao(conn.get_conn())
    #
    # sub_dao.create([
    #     {
    #         "id": "asdfasdf654",
    #         "etag": "sublike",
    #         "channel_id": "a6ed54f"
    #     },
    #     {
    #         "id": "00654sdvsd",
    #         "etag": "sublike",
    #         "channel_id": "a6ed54f"
    #     }
    # ])
    # # TODO: No todo necesita oauth. Leer docu y ver que hacer con que
    #
    # yt_api_handler = YtApiHandler()
    # playlist_id="RDzqdekzdlIM8"
    #
    #
    # # response = yt_api_handler.get_playlist_items_by_id(playlist_id,False)
    # # response = yt_api_handler.get_channel("UC4JX40jDee_tINbkjycV4Sg")
    # response = yt_api_handler.get_video_by_id("dXfqS5uLY24")
    # print(json.dumps(response,indent=4))
    #
    # # data = json.loads(response)
    # # data = dict(response).items()
    # # print(type(data))
    # # print(data.mapping.keys())
    # # it = dict(data.mapping.items())
    # # for k in it.keys():
    # #     print(k)
    #
    # print(sub_dao.get_by_id("00654sdvsd"))
    # print(sub_dao.get_all())
    #
    # vid_cat_dato = VideoCategoryDao(conn.get_conn())
    # vid_cat_dato.create([
    #     {
    #         "id": "a6s8d4fv68s",
    #         "etag":"vidcat",
    #         "title":"gaming"
    #     }
    # ])
    #
    # print(vid_cat_dato.get_all())
    # #
    # print(response)
    # for item in response["items"]:
    #     print(item["snippet"]["title"])
    #     print(item["snippet"]["resourceId"]["videoId"])

    # ==============================================
    # client = YtApiHandler()
    # video = client.get_playlist_items_by_id("PLCS_gXg8EB1I", False)
    # video = client.get_video_by_id("2iIehGgOM7Y")
    with open("example_json_files/videoListResponse.json", mode="r", encoding='utf-8') as f:
        video = json.loads(f.read())
    with open("example_json_files/subscriptionListResponse.json", mode="r", encoding='utf-8') as f:
        sub = json.loads(f.read())
    video_json = json.dumps(video, indent=4)

    # ==============================================
    # dto = VideoCategoryModel("65ads4fa","5sd4f6","cine")
    # print(dto.__dict__)
    # print(dto.__dict__.keys())
    # for i in dto.__dict__.values():
    #     print(type(i), i)
    #
    # print("===========\n")
    #
    # print(f"sub: type={type(sub)}")
    # for k,v in sub.items():
    #     print(f"{k}: type={type(v)}")
    #     if k == "items":
    #         for i in sub["items"]:
    #             print("== ==")
    #             for ik,iv in i.items():
    #                 print(f"\t{ik}: type={type(iv)}")

    # ==============================================
    parse_json(video)


