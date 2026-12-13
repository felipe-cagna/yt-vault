from api import YtApiHandler
import logging


logger = logging.getLogger(__name__)

class YtApiController:
    def __init__(self):
        self.handler = YtApiHandler(True)
        logger.info(f"API Handler started")

    # Get by Id
    def get_video_by_id(self, video_id: str) -> list[dict]:
        part = [
            "contentDetails",
            "id",
            "liveStreamingDetails",
            "paidProductPlacementDetails",
            "player",
            "snippet",
            "statistics",
            "status",
            "topicDetails",
        ]
        fields = (
            "items("
            "contentDetails(duration),"
            "id,"
            "etag,"
            "liveStreamingDetails,"
            "paidProductPlacementDetails,"
            "player,"
            "snippet(publishedAt,channelId,title,description,thumbnails(default),tags,categoryId),"
            "statistics(viewCount,likeCount,commentCount),"
            "status(privacyStatus),"
            "topicDetails)"
        )
        return self.handler.request_video(video_id, part, fields)

    def get_channel_by_id(self, channel_id: str) -> list[dict]:
        part = [
            "id",
            "snippet",
            "statistics",
            "status",
            "topicDetails",
        ]
        fields = (
            "items("
            "id,"
            "etag,"
            "snippet(title,description,customUrl,publishedAt,thumbnails(default)),"
            "statistics(viewCount,subscriberCount,videoCount),"
            "status(privacyStatus),"
            "topicDetails)"
        )
        return self.handler.request_channel(channel_id, part, fields)

    def get_playlist_by_id(self, playlist_id: str, mine=False) -> list[dict]:
        part = [
            "contentDetails",
            "id",
            "player",
            "snippet",
            "status",
        ]
        fields = (
            "items("
            "contentDetails,"
            "id,"
            "etag,"
            "snippet(publishedAt,channelId,title,description,thumbnails(default)),"
            "status)"
        )
        return self.handler.request_playlist(playlist_id, part, fields, mine)

    def get_playlist_items(self, playlist_id: str, my_playlist=False) -> list[dict]:
        part = [
            "id",
            "snippet",
            "status",
        ]
        fields = ""
        return self.handler.request_playlist_items(
            playlist_id=playlist_id,
            part_items=part,
            fields=fields,
            my_playlist=my_playlist
        )

    # Get My Data
    def get_my_channel(self) -> list[dict]:
        part = [
            "id",
            "snippet",
            "statistics",
            "status",
            "topicDetails",
        ]
        fields = (
            "items("
            "id,"
            "etag,"
            "snippet(title,description,customUrl,publishedAt,thumbnails(default)),"
            "statistics(viewCount,subscriberCount,videoCount),"
            "status(privacyStatus),"
            "topicDetails)"
        )
        return self.handler.request_my_channel(part, fields)

    def get_my_subscriptions(self) -> list[dict]:
        part = [
            "contentDetails",
            "id",
            "snippet",
        ]
        fields = ""
        return self.handler.request_subscriptions(part, fields)

    def get_my_playlists(self):
        part = [
            "contentDetails",
            "id",
            "player",
            "snippet",
            "status",
        ]
        fields = ""
        return self.handler.request_my_playlists(part, fields)

    # Get many
    def get_video_categories(self) -> list[dict]:
        part_items = [
            "id",
            "snippet"
        ]
        fields = ""
        return self.handler.request_video_categories(part_items, fields)
