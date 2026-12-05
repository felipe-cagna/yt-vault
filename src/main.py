import json

from api import YtApiHandler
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
    ...
