# Functions
# Download order: video_categories > subscriptions > playlists > playlist_items > channels > videos
# Convert
# Persistence order: video_categories > channels > subscriptions > videos > playlists > playlist_items
# - check sync??
# - partial sync??

from api.yt_controller import YtApiController
from daos.daos import VideoCategoryDao, SubscriptionDao, PlaylistDao, PlaylistItemDao, ChannelDao, VideoDao
from persistence.db_connection import DBConnector
from services import converter
import logging

logger = logging.getLogger(__name__)


class SyncService:
    def __init__(self):
        self.YT_CONTROLLER = YtApiController()
        self.db_connection = DBConnector().get_conn()
        self.video_categories = []
        self.subscriptions = []
        self.playlists = []
        self.playlist_items = []
        self.channels = []
        self.videos = []

    def _get_yt_data(self) -> None:
        self.video_categories = self.YT_CONTROLLER.get_video_categories()
        logger.info(f"Getting YouTube Data (video_categories) size: {len(self.video_categories)}")
        self.subscriptions = self.YT_CONTROLLER.get_my_subscriptions()
        logger.info(f"Getting YouTube Data (subscriptions) size: {len(self.subscriptions)}")
        self.playlists = self.YT_CONTROLLER.get_my_playlists()
        logger.info(f"Getting YouTube Data (playlists) size: {len(self.playlists)}")

        for playlist in self.playlists:
            playlist_id = playlist["id"]
            self.playlist_items += self.YT_CONTROLLER.get_playlist_items(playlist_id, True)
        logger.info(f"Getting Youtube Data(playlist_items) size: {len(self.playlists)}")

        for sub in self.subscriptions:
            channel_id = sub["snippet"]["resourceId"]["channelId"]
            self.channels += self.YT_CONTROLLER.get_channel_by_id(channel_id)
        logger.info(f"Getting Youtube Data(channels) size: {len(self.subscriptions)}")

        for item in self.playlist_items:
            video_id = item["snippet"]["resourceId"]["videoId"]
            self.videos += self.YT_CONTROLLER.get_video_by_id(video_id)
        logger.info(f"Getting Youtube Data(videos) size: {len(self.playlist_items)}")

    def _persist_data(self) -> None:
        logger.info(f"Converting/Persisting data [video_categories]")
        for i in self.video_categories:
            dto = converter.to_video_category(i)
            dao = VideoCategoryDao(self.db_connection)
            # dao.create([dto])
            print(dto)

        logger.info(f"Converting/Persisting data [subscriptions]")
        for i in self.subscriptions:
            dto = converter.to_subscription(i)
            dao = SubscriptionDao(self.db_connection)
            #             dao.create([dto])
            print(dto)

        logger.info(f"Converting/Persisting data [playlists]")
        for i in self.playlists:
            dto = converter.to_playlist(i)
            dao = PlaylistDao(self.db_connection)
            #             dao.create([dto])
            print(dto)

        logger.info(f"Converting/Persisting data [playlist_items]")
        for i in self.playlist_items:
            dto = converter.to_playlist_item(i)
            dao = PlaylistItemDao(self.db_connection)
            #             dao.create([dto])
            print(dto)

        logger.info(f"Converting/Persisting data [channels]")
        for i in self.channels:
            dto = converter.to_channel(i)
            dao = ChannelDao(self.db_connection)
            #             dao.create([dto])
            print(dto)

        logger.info(f"Converting/Persisting data [videos]")
        for i in self.videos:
            dto = converter.to_video(i)
            dao = VideoDao(self.db_connection)
            #             dao.create([dto])
            print(dto)
