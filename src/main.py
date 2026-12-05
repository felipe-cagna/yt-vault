import json

from api.yt_controller import YtApiController


def print_object(data):
    json_data = json.dumps(data, indent=4)
    print(json_data)

CONTROLLER = YtApiController()

# TODO:
#     Test class to see how attributes can be changed later.
#     Need to split YtAPiHandler so it returns a list instead of dict. Also, should change part so request is smaller,
#         more efficient and easier to navigate. Also, converter should not be so meshed with it, so needs decoupling
#     May need to build a dto so finally separating from using models as dtos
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
    pl_id = 'PLPxObPhv0aT8xesNyQRw4nJZJKJQSSzLD'
    vid_id = 'uPhTSsZBOF0'
    ch_id = 'UCwU4L0uOlj03mdyBPKdTokg'

    print_object(CONTROLLER.get_playlist_by_id(pl_id))
    print_object(CONTROLLER.get_video_by_id(vid_id))
    print_object(CONTROLLER.get_channel_by_id(ch_id))
