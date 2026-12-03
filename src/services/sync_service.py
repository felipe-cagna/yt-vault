# Functions
# - download all data.
#    Download(PERSISTENCE) order: [video_cat, channel, subscription, video, playlist, playlist_item]
#    (downloading per se is not the problem, saving it on database will be)
# - check sync??
# - partial sync??
from api import YtApiHandler


class SyncService:
    def __init__(self):
        self.yt_handler = YtApiHandler()

    def populate_db(self):
        # downl. json
        # convert json > dto
        # persist
        # repeat x6
        ...


