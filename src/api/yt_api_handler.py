from api import ApiClient

# TODO. Change output of functions to only relevant -> "items": []. Should return "list"(of items:dict) instead of "dict"
#   Modify parts and fields so that API calls are more network/performance efficient
class YtApiHandler:
    def __init__(self, oauth: bool = False):
        # TODO Temporary parameter to turn oauth on or off(When there is not client_secret.json file it raises error).
        self.__CLIENT__ = ApiClient()
        self.yt_api_resource = self.__CLIENT__.get_api_resource()
        if oauth:
            self.yt_oauth_resource = self.__CLIENT__.get_oauth_resource()

    def _subscriptions_request(self, part_items: list, page_token=""):
        request = self.yt_oauth_resource.subscriptions().list(
            part=part_items,
            maxResults=25,
            mine=True,
            pageToken=page_token
        )
        return request.execute()

    def _videos_request(self, part_items: list, token=""):
        request = self.yt_api_resource.videos().list(
            part=part_items,
            fields="items(snippet(title,channelId))",
            chart="mostPopular",
            maxResults=10,
            pageToken=token
        )
        return request.execute()

    def _playlist_items_request_api(self, part_items: list, playlist_id: str, token=""):
        request = self.yt_api_resource.playlistItems().list(
            part=part_items,
            playlistId=playlist_id,
            pageToken=token,
            maxResults=20
        )
        return request.execute()

    # No Oauth(Only API)
    def get_channel_by_id(self, channel_id: str) -> dict:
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

    def get_video_categories(self) -> dict:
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

    def get_video_by_id(self, video_id: str) -> dict:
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

    def get_videos(self) -> dict:
        part_items = [
            "id",
            "snippet",
            # "contentDetails",
            # "status",
            # "statistics",
            # "paidProductPlacementDetails",
            # "player",
            # "topicDetails",
            # "liveStreamingDetails",
            # "localizations",
        ]
        results = self._videos_request(part_items)
        # Use of for loop better than while in this case to limit results.
        token = ""
        if "nextPageToken" in results:
            token = results["nextPageToken"]
        for i in range(5):
            new_result = self._videos_request(part_items, token)
            results["items"] += new_result["items"]
            if "nextPageToken" in new_result:
                results["nextPageToken"] = new_result["nextPageToken"]
            else:
                results["nextPageToken"] = ""
        return results

    # With OAuth
    def get_my_channel(self) -> dict:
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

    def get_playlist_items(self, playlist_id: str, mine: bool) -> dict:
        part_items = [
            "id",
            "contentDetails"
        ]
        search_next_page = False
        if not mine:
            results = self._playlist_items_request_api(
                part_items=part_items,
                playlist_id=playlist_id
            )
            token = ""
            if "nextPageToken" in results:
                token = results["nextPageToken"]
                search_next_page = True
            while search_next_page:
                new_results = self._playlist_items_request_api(
                    part_items=part_items,
                    playlist_id=playlist_id,
                    token=token
                )

                results["items"] += new_results["items"]
                if "nextPageToken" in new_results:
                    token = new_results["nextPageToken"]
                else:
                    search_next_page = False

            return results
        else:
            request = self.yt_oauth_resource.playlistItems().list(
                part=part_items,
                playlistId=playlist_id,
                maxResults=20
            )
            return request.execute()

    def get_my_playlists(self) -> dict:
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

    def get_my_subscriptions(self) -> dict:
        part_items = [
            "id",
            "snippet"
        ]
        request = self._subscriptions_request(part_items=part_items)
        token = ""
        search_next_page = False
        if "nextPageToken" in request:
            token = request["nextPageToken"]
            search_next_page = True
        while search_next_page:
            new_request = self._subscriptions_request(part_items=part_items, page_token=token)
            request["items"] += new_request["items"]
            if "nextPageToken" in new_request:
                token = new_request["nextPageToken"]
            else:
                search_next_page = False
        return request

    def close_client(self) -> None:
        self.yt_oauth_resource.close()
        self.yt_api_resource.close()
