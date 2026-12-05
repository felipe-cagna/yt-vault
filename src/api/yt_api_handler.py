from api import ApiClient


# TODO: Modify parts and fields so that API calls are more network/performance efficient
class YtApiHandler:
    def __init__(self, oauth: bool = False):
        self.__CLIENT__ = ApiClient()
        self.yt_api_resource = self.__CLIENT__.get_api_resource()
        if oauth:
            ...
        self.yt_oauth_resource = self.__CLIENT__.get_oauth_resource()

    def request_video(self, video_id: str, part_items: list, fields: list) -> list:
        request = self.yt_api_resource.videos().list(
            part=part_items,
            id=video_id
        ).execute()
        return request['items']

    def request_channel(self, channel_id: str, part_items: list, fields: list) -> list:
        request = self.yt_api_resource.channels().list(
            part=part_items,
            id=channel_id
        ).execute()
        return request['items']

    def request_playlist(self, playlist_id: str, part_items: list, fields: list, mine) -> list:
        if mine:
            request = self.yt_oauth_resource.playlists().list(
                part=part_items,
                id=playlist_id,
                mine=True
            ).execute()
        else:
            request = self.yt_api_resource.playlists().list(
                part=part_items,
                id=playlist_id
            ).execute()
        return request['items']

    def request_playlist_items(self, playlist_id: str, part_items: list, fields: list) -> list:
        token = ''
        max_results = 25
        request = self.yt_oauth_resource.playlistItems().list(
            part=part_items,
            playlistId=playlist_id,
            maxResults=max_results
        ).execute()

        times = int(request['pageInfo']['totalResults'] / request['pageInfo']['resultsPerPage'])
        if "nextPageToken" in request:
            token = request["nextPageToken"]
        for i in range(times):
            new_results = self.yt_oauth_resource.playlistItems().list(
                part=part_items,
                playlistId=playlist_id,
                token=token,
                maxResults=max_results
            ).execute()
            request["items"] += new_results["items"]
            if "nextPageToken" in new_results:
                token = new_results["nextPageToken"]
        return request['items']

    def request_my_channel(self, part_items: list, fields: list) -> list:
        request = self.yt_oauth_resource.channels().list(
            part=part_items,
            mine=True
        ).execute()
        return request['items']

    def request_subscriptions(self, part_items: list, fields: list) -> list:
        token = ""
        max_results = 25
        request = self.yt_oauth_resource.subscriptions().list(
            part=part_items,
            maxResults=max_results,
            mine=True,
            pageToken=token
        ).execute()
        times = int(request['pageInfo']['totalResults'] / request['pageInfo']['resultsPerPage'])
        if "nextPageToken" in request:
            token = request["nextPageToken"]
        for i in range(times):
            new_request = self.yt_oauth_resource.subscriptions().list(
                part=part_items,
                maxResults=max_results,
                mine=True,
                pageToken=token
            ).execute()
            request["items"] += new_request["items"]
            if "nextPageToken" in new_request:
                token = new_request["nextPageToken"]
        return request['items']

    def get_my_playlists(self, part_items: list, fields: list) -> list:
        max_results = 25
        request = self.yt_oauth_resource.playlists().list(
            part=part_items,
            maxResults=max_results,
            mine=True
        ).execute()
        return request['items']

    def request_video_categories(self, part_items: list, fields: list) -> list:
        request = self.yt_api_resource.videoCategories().list(
            part=part_items,
            hl="es",
            regionCode="ES"
        ).execute()
        return request['items']

    def request_videos(self, part_items: list, fields: list) -> list:
        token = ""
        times = 5
        request = self.yt_api_resource.videos().list(
            part=part_items,
            fields="items(snippet(title,channelId))",
            chart="mostPopular",
            maxResults=10,
            pageToken=token
        ).execute()
        if "nextPageToken" in request:
            token = request["nextPageToken"]
        for i in range(times):
            new_result = self.yt_api_resource.videos().list(
                part=part_items,
                fields="items(snippet(title,channelId))",
                chart="mostPopular",
                maxResults=10,
                pageToken=token
            ).execute()
            request["items"] += new_result["items"]
            if "nextPageToken" in new_result:
                request["nextPageToken"] = new_result["nextPageToken"]
            else:
                request["nextPageToken"] = ""
        return request['items']

    def close_client(self) -> None:
        self.yt_oauth_resource.close()
        self.yt_api_resource.close()
