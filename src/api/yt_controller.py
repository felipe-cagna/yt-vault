from api import YtApiHandler


class YtApiController:
    def __init__(self):
        self.handler = YtApiHandler()

    # Get by Id
    def get_video_by_id(self, video_id: str) -> list[dict]:
        part_items = [
            "id",
            "snippet",
            "contentDetails",
            "status",
            "statistics",
            "paidProductPlacementDetails",
            "player",
            "topicDetails",
            "liveStreamingDetails",
            "localizations",
        ]
        fields = []
        return self.handler.request_video(video_id, part_items, fields)

    def get_channel_by_id(self, channel_id: str) -> list[dict]:
        part_items = [
            "id",
            "snippet",
            "statistics",
            "topicDetails",
            "brandingSettings"
        ]
        fields = []
        return self.handler.request_channel(channel_id, part_items, fields)

    def get_playlist_by_id(self, playlist_id: str, mine=False) -> list[dict]:
        part_items = [
            'snippet'
        ]
        fields = []
        return self.handler.request_playlist(playlist_id, part_items, fields, mine)

    def get_playlist_items(self, playlist_id: str) -> list[dict]:
        part_items = [
            "id",
            "contentDetails"
        ]
        fields = []
        return self.handler.request_playlist_items(playlist_id=playlist_id,part_items=part_items, fields=fields)

    # Get My Data
    def get_my_channel(self) -> list[dict]:
        part_items = [
            "id",
            "snippet",
            "status"
        ]
        fields = []
        return self.handler.request_my_channel(part_items, fields)

    def get_my_subscriptions(self) -> list[dict]:
        part_items = [
            "id",
            "snippet"
        ]
        fields = []
        return self.handler.request_subscriptions(part_items, fields)

    def get_my_playlists(self):
        part_items = [
            "id",
            "snippet",
            "status",
            "contentDetails"
        ]
        fields = []
        return self.handler.get_my_playlists(part_items, fields)

    # Get many
    def get_video_categories(self) -> list[dict]:
        part_items = [
            "id",
            "snippet"
        ]
        fields = []
        return self.handler.request_video_categories(part_items, fields)

    def get_videos(self) -> list[dict]:
        part_items = [
            "id",
            "snippet"
        ]
        fields = []
        return self.handler.request_videos(part_items, fields)
