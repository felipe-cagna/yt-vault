from api import ApiClient


class YtApiHandler:
    def __init__(self):
        self.__CLIENT__ = ApiClient()
        self.yt_api_resource = self.__CLIENT__.get_api_resource()
        self.yt_oauth_resource = self.__CLIENT__.get_oauth_resource()

    def __get_next_page__(self, input):
        # TODO
        ...

    # No Oauth(Only API)
    def get_channel(self, channel_id: str):
        request = self.yt_api_resource.channels().list(
            part="id,brandingSettings,snippet,statistics,topicDetails",
            id=channel_id
        )
        return request.execute()

    def get_video_categories(self):
        request = self.yt_api_resource.videoCategories().list(
            part="id,snippet",
            hl="es",
            regionCode="ES"
        )
        return request.execute()

    def get_video_by_id(self, video_id: str):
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
        request = self.yt_api_resource.videos().list(
            part=part_items,
            id=video_id
        )
        return request.execute()

    # With OAuth
    def get_my_channel(self):
        request = self.yt_oauth_resource.channels().list(
            part="id,snippet,status",
            mine=True
        )
        return request.execute()

    def get_playlist_items_by_id(self, playlist_id: str, mine: bool):
        if not mine:
            request = self.yt_api_resource.playlistItems().list(
                part="id,snippet,contentDetails,status",
                playlistId=playlist_id
            )
            return request.execute()
        else:
            request = self.yt_oauth_resource.playlistItems().list(
                part="id,snippet,contentDetails,status",
                playlistId=playlist_id
            )
            return request.execute()

    def get_my_playlists(self):
        request = self.yt_oauth_resource.playlists().list(
            part="id,snippet,status,contentDetails,player",
            maxResults=25,
            mine=True
        )
        return request.execute()

    def get_my_subscriptions(self):
        # TODO solve pageToken to next or previous
        request = self.yt_oauth_resource.subscriptions().list(
            part="id,snippet,contentDetails",
            maxResults=50,
            mine=True,
            mySubscribers=True,
            pageToken=""
        )
        return request.execute()

    def close_client(self) -> None:
        self.yt_oauth_resource.close()
        self.yt_api_resource.close()
