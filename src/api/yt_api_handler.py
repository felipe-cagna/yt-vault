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
        part_items = [
            "id",
            "snippet",
            "statistics",
            "topicDetails",
            "brandingSettings"
        ]
        request = self.yt_api_resource.channels().list(
            part=part_items,
            id=channel_id
        )
        return request.execute()

    def get_video_categories(self):
        part_items = [
            "id",
            "snippet"
        ]
        request = self.yt_api_resource.videoCategories().list(
            part=part_items,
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
        part_items = [
            "id",
            "snippet",
            "status"
        ]
        request = self.yt_oauth_resource.channels().list(
            part=part_items,
            mine=True
        )
        return request.execute()

    def get_playlist_items_by_id(self, playlist_id: str, mine: bool):
        part_items = [
            "id",
            "contentDetails"
        ]
        if not mine:
            request = self.yt_api_resource.playlistItems().list(
                part=part_items,
                playlistId=playlist_id
            )
            return request.execute()
        else:
            request = self.yt_oauth_resource.playlistItems().list(
                part=part_items,
                playlistId=playlist_id
            )
            return request.execute()

    def get_my_playlists(self):
        part_items = [
            "id",
            "snippet",
            "status",
            "contentDetails"
        ]
        request = self.yt_oauth_resource.playlists().list(
            part=part_items,
            maxResults=25,
            mine=True
        )
        return request.execute()

    def get_my_subscriptions(self):
        # TODO solve pageToken to next or previous
        part_items = [
            "id",
            "snippet",
            "contentDetails"
        ]
        request = self.yt_oauth_resource.subscriptions().list(
            part=part_items,
            maxResults=50,
            mine=True,
            mySubscribers=True,
            pageToken=""
        )
        return request.execute()

    def close_client(self) -> None:
        self.yt_oauth_resource.close()
        self.yt_api_resource.close()
