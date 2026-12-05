# Functions
# Download order: video_categories > subscriptions > playlists > playlist_items > channels > videos
# Convert
# Persistence order: video_categories > channels > subscriptions > videos > playlists > playlist_items
# - check sync??
# - partial sync??
from api import YtApiHandler
from daos.daos import VideoCategoryDao, SubscriptionDao, PlaylistDao, PlaylistItemDao, ChannelDao, VideoDao
from services import converter


class SyncService:
    def __init__(self):
        self.API_CLIENT = YtApiHandler()
        self.video_categories = []
        self.subscriptions = []
        self.playlists = []
        self.playlist_items = []
        self.channels = []
        self.videos = []

    def _get_yt_data(self) -> None:
        self.video_categories = self.API_CLIENT.request_video_categories()
        self.subscriptions = self.API_CLIENT.request_subscriptions()
        self.playlists = self.API_CLIENT.request_my_playlists()

        for playlist in self.playlists:
            playlist_id = playlist["id"]
            self.playlist_items += self.API_CLIENT.request_playlist_items(playlist_id, mine=True)

        for sub in self.subscriptions:
            channel_id = sub["snippet"]["resourceId"]["channelId"]
            self.channels += self.API_CLIENT.request_channel(channel_id)

        for item in self.playlist_items:
            video_id = item["snippet"]["resourceId"]["videoId"]
            self.videos += self.API_CLIENT.request_video(video_id)

    def _persist_data(self) -> None:
        for i in self.video_categories:
            dto = converter.to_video_category(i)
            dao = VideoCategoryDao(dto)
            dao.create([dto])

        for i in self.subscriptions:
            dto = converter.to_subscription(i)
            dao = SubscriptionDao(dto)
            dao.create([dto])

        for i in self.playlists:
            dto = converter.to_playlist(i)
            dao = PlaylistDao(dto)
            dao.create([dto])

        for i in self.playlist_items:
            dto = converter.to_playlist_item(i)
            dao = PlaylistItemDao(dto)
            dao.create([dto])

        for i in self.channels:
            dto = converter.to_channel(i)
            dao = ChannelDao(dto)
            dao.create([dto])

        for i in self.videos:
            dto = converter.to_video(i)
            dao = VideoDao(dto)
            dao.create([dto])
