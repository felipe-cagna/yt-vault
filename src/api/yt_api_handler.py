from api import ApiClient


class YtApiHandler:
    def __init__(self):
        self.yt_resource = ApiClient().get_api_resource()

    def __get_next_page__(self, input):
        ...

    def get_my_channel(self):
        request = self.yt_resource.channels().list(
            part="id,snippet,contentDetails,statistics,topicDetails,status,brandingSettings,contentOwnerDetails,localizations",
            mine=True
        )
        return request.execute()

    def get_channel(self, channel_id: str):
        request = self.yt_resource.channels().list(
            part="id,snippet,contentDetails,statistics,topicDetails,status,brandingSettings,contentOwnerDetails,localizations",
            id=channel_id
        )
        return request.execute()

    def get_playlist_items_by_id(self, playlist_id: str):
        request = self.yt_resource.playlistItems().list(
            part="id,snippet,contentDetails,status",
            playlistId=playlist_id
        )
        return request.execute()

    def get_my_playlists(self):
        request = self.yt_resource.playlists().list(
            part="id,snippet,status,contentDetails,player,localizations",
            maxResults=25,
            mine=True
        )
        return request.execute()

    def get_my_subscriptions(self):
        # TODO solve pageToken to next or previous
        request = self.yt_resource.subscriptions().list(
            part="id,snippet,contentDetails,subscriberSnippet",
            maxResults=50,
            mine=True,
            mySubscribers=True,
            pageToken=""
        )
        return request.execute()

    def get_video_categories(self):
        request = self.yt_resource.videoCategories().list(
            part="id,snippet",
            hl="es",
            regionCode="ES"
        )
        return request.execute()

    def get_video_by_id(self, video_id: str):
        request = self.yt_resource.videos().list(
            part="id,snippet,contentDetails,status,statistics,paidProductPlacementDetails,player,topicDetails,recordingDetails,liveStreamingDetails,brandPartner,localizations",
            id=video_id
        )
        return request.execute()

    def close_client(self):
        self.yt_resource.close()
