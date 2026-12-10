import json
from api.yt_controller import YtApiController


def print_object(data):
    json_data = json.dumps(data, indent=4)
    print(json_data)


CONTROLLER = YtApiController()

# TODO:
#     May need to build a dto so finally separating from using models as dtos
if __name__ == "__main__":
    ...
