import sys
import json

from api import YtApiHandler
from pathlib import Path


def print_object(yt_object):
    print(yt_object.__class__.__name__)
    total_size = 0
    for k, v in yt_object.__dict__.items():
        v_size = sys.getsizeof(v)
        total_size += v_size
        print(f"{v_size}b\t'{k}': {v}")
    print(f"============== Total Size:{total_size} bytes ==============\n")


def print_dict(path: str):
    Path("output.txt").open(mode="a+").write(f"==================== {path} ====================\n")
    data = json.loads(Path(path).open().read())
    print(data)
    parse_data(data)


def parse_data(data):
    data_type = type(data)
    if data_type is str:
        # print(data)
        return
    elif data_type is list:
        parse_data(data[0])
    elif data_type is dict:
        for k, v in data.items():
            line = f"{k}\n"
            Path("output.txt").open(mode="a+").write(line)
            parse_data(v)
    else:
        pass


def getdict(dto):
    print(f"\n================== {dto.__class__.__name__} ==================")
    for k, v in dto.__dict__.items():
        print(k, ":", v)


API_CLIENT = YtApiHandler()

"""
TODO:
Test class to see how attributes can be changed later.
Need to split YtAPiHandler so it returns a list instead of dict. Also, should change part so request is smaller,
    more efficient and easier to navigate. Also, converter should not be so meshed with it, so needs decoupling
May need to build a dto so finally separating from using models as dtos
"""

if __name__ == "__main__":
    json_files = [
        "example_json_files/videoCategoryListResponse.json",
        "example_json_files/playlistItemListResponse.json",
        "example_json_files/playlistListResponse.json",
        "example_json_files/videoListResponse.json",
        "example_json_files/channelListResponse.json",
        "example_json_files/_myChannelListResponse.json",
        "example_json_files/subscriptionListResponse.json",
    ]

    # data = json.loads(Path("example_json_files/videoCategoryListResponse.json").open().read())["items"][0]
    # getdict(converter.to_video_category(data))
    #
    # data = json.loads(Path("example_json_files/playlistItemListResponse.json").open().read())["items"][0]
    # getdict(converter.to_playlist_item(data))
    #
    # data = json.loads(Path("example_json_files/playlistListResponse.json").open().read())["items"][0]
    # getdict(converter.to_playlist(data))
    #
    # data = json.loads(Path("example_json_files/videoListResponse.json").open().read())["items"][0]
    # getdict(converter.to_video(data))
    #
    # data = json.loads(Path("example_json_files/channelListResponse.json").open().read())["items"][0]
    # getdict(converter.to_channel(data))
    #
    # data = json.loads(Path("example_json_files/subscriptionListResponse.json").open().read())["items"][0]
    # getdict(converter.to_subscription(data))

    # pli = API_CLIENT.get_playlist_items_by_id("PL4fGSI1pDJn5kI81J1fYWK5eZRl1zJ5kM",False)
    # print(json.dumps(pli,indent=4))
    # ======================  ==========================
    # response = API_CLIENT.get_playlist_items("PL4fGSI1pDJn5kI81J1fYWK5eZRl1zJ5kM", False)
    # print(len(response["items"]))
    # print("nextPageToken" in response)
    # print("" != response["nextPageToken"])
    # print(json.dumps(response, indent=4))

    r = API_CLIENT.get_videos()
    print(json.dumps(r,indent=4))


    # ======================  ==========================
