from api import ApiClient


# TODO Create pagination solver
class YtApiHandler:
    def __init__(self):
        self.__CLIENT__ = ApiClient()
        self.yt_api_resource = self.__CLIENT__.get_api_resource()
        # TODO uncomment on production. Leave commented for testing without credentials
        self.yt_oauth_resource = self.__CLIENT__.get_oauth_resource()

    def __get_next_page__(self, data: dict):
        ...

    def __subscriptions_request__(self, part_items: list, page_token=""):
        request = self.yt_oauth_resource.subscriptions().list(
            part=part_items,
            maxResults=25,
            mine=True,
            # mySubscribers=True,
            pageToken=page_token
        )
        return request.execute()

    def __videos_request__(self, part_items:list, token=""):
        request = self.yt_api_resource.videos().list(
            part=part_items,
            chart="mostPopular",
            maxResults=10,
            pageToken=token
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
            # "snippet",
            # "contentDetails",
            # "status",
            # "statistics",
            # "paidProductPlacementDetails",
            # "player",
            # "topicDetails",
            # "liveStreamingDetails",
            # "localizations",
        ]
        results = self.__videos_request__(part_items)
        # while "nextPageToken" in results:

        token_list = []
        for i in range(10):
            token = results["nextPageToken"]
            token_list.append(token)
            new_result = self.__videos_request__(part_items,token)
            results["items"] += new_result["items"]
            if "nextPageToken" in new_result:
                results["nextPageToken"] = new_result["nextPageToken"]
            else:
                results["nextPageToken"] = ""
        print(f"tokens used: {token_list}")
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

    def get_playlist_items_by_id(self, playlist_id: str, mine: bool) -> dict:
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
        # request = self.yt_oauth_resource.subscriptions().list(
        #     part=part_items,
        #     maxResults=50,
        #     mine=True,
        #     mySubscribers=True,
        #     pageToken=""
        # )

        token_list = []
        request = self.__subscriptions_request__(part_items=part_items)
        times = int(request["pageInfo"]["totalResults"] / request["pageInfo"]["resultsPerPage"])
        count = 0
        for i in range(times):
            token = request["nextPageToken"]
            token_list.append(token)
            new_request = self.__subscriptions_request__(part_items=part_items,page_token=token)
            request["items"] += new_request["items"]
            if "nextPageToken" in new_request:
                request["nextPageToken"] = new_request["nextPageToken"]

            count += 1
            print(f"\r{count}")
        print(f"Used tokens: {token_list}")
        print(f"items: {len(request["items"])}")
        return request

    def close_client(self) -> None:
        self.yt_oauth_resource.close()
        self.yt_api_resource.close()
