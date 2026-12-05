import json

from api import ApiClient


# TODO: Modify parts and fields so that API calls are more network/performance efficient
class YtApiHandler:
    def __init__(self, oauth: bool = False):
        self.__CLIENT__ = ApiClient()
        self.yt_api_resource = self.__CLIENT__.get_api_resource()
        if oauth:
            self.yt_oauth_resource = self.__CLIENT__.get_oauth_resource()

    def request_video(self, video_id: str, part_items: list, fields: str) -> list:
        request = self.yt_api_resource.videos().list(
            part=part_items,
            fields=fields,
            id=video_id
        ).execute()
        return request["items"]

    def request_channel(self, channel_id: str, part_items: list, fields: str) -> list:
        request = self.yt_api_resource.channels().list(
            part=part_items,
            fields=fields,
            id=channel_id
        ).execute()
        return request["items"]

    def request_playlist(self, playlist_id: str, part_items: list, fields: str, mine) -> list:
        if mine:
            request = self.yt_oauth_resource.playlists().list(
                part=part_items,
                fields=fields,
                id=playlist_id,
                mine=True
            ).execute()
        else:
            request = self.yt_api_resource.playlists().list(
                part=part_items,
                fields=fields,
                id=playlist_id
            ).execute()
        return request["items"]

    def request_playlist_items(self, playlist_id: str, part_items: list, fields: str, my_playlist=False) -> list:
        token = ""
        max_results = 25
        resource = self.yt_api_resource
        if my_playlist:
            resource = self.yt_oauth_resource

        request = resource.playlistItems().list(
            part=part_items,
            fields=fields,
            playlistId=playlist_id,
            maxResults=max_results
        ).execute()

        next_page = False
        if "nextPageToken" in request:
            next_page = True
            token = request["nextPageToken"]
        while next_page:
            new_results = resource.playlistItems().list(
                part=part_items,
                fields=fields,
                playlistId=playlist_id,
                pageToken=token,
                maxResults=max_results
            ).execute()
            request["items"] += new_results["items"]
            if "nextPageToken" in new_results:
                token = new_results["nextPageToken"]
            else:
                next_page = False

        return request["items"]

    def request_my_channel(self, part_items: list, fields: str) -> list:
        request = self.yt_oauth_resource.channels().list(
            part=part_items,
            fields=fields,
            mine=True
        ).execute()
        return request["items"]

    def request_subscriptions(self, part_items: list, fields: str) -> list:
        token = ""
        max_results = 25
        request = self.yt_oauth_resource.subscriptions().list(
            part=part_items,
            fields=fields,
            maxResults=max_results,
            mine=True,
            pageToken=token
        ).execute()

        next_page = False
        if "nextPageToken" in request:
            next_page = True
            token = request["nextPageToken"]
        while next_page:
            new_request = self.yt_oauth_resource.subscriptions().list(
                part=part_items,
                fields=fields,
                maxResults=max_results,
                mine=True,
                pageToken=token
            ).execute()
            request["items"] += new_request["items"]
            if "nextPageToken" in new_request:
                token = new_request["nextPageToken"]
            else:
                next_page = False
        return request["items"]

    def request_my_playlists(self, part_items: list, fields: str) -> list:
        max_results = 25
        request = self.yt_oauth_resource.playlists().list(
            part=part_items,
            fields=fields,
            maxResults=max_results,
            mine=True
        ).execute()
        return request["items"]

    def request_video_categories(self, part_items: list, fields: str) -> list:
        request = self.yt_api_resource.videoCategories().list(
            part=part_items,
            fields=fields,
            hl="es",
            regionCode="ES"
        ).execute()
        return request["items"]

    def close_client(self) -> None:
        self.yt_oauth_resource.close()
        self.yt_api_resource.close()
