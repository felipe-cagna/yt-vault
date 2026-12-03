import requests
from models.models import *


def _get_thumbnail_pic(url: str):
    return requests.request("GET", url).content


class Converter:
    """
    Converter for each Entity. They handle the json/dict inside "items"
    """

    def __init__(self, data: dict):
        self.data = data
        self.snippet: dict = self.data["snippet"]

    def to_channel(self):
        thumbnail_url = str(self.snippet["thumbnails"]["default"]["url"])

        return ChannelModel(
            channel_id=self.data["id"],
            etag=self.data["etag"],
            title=self.snippet["title"],
            description=self.snippet["description"],
            custom_url=self.snippet["customUrl"],
            thumbnail_url=thumbnail_url,
            thumbnail_pic=_get_thumbnail_pic(thumbnail_url),
            country=self.snippet["country"],
            subscribers=self.data["statistics"]["subscriberCount"],
            view_count=self.data["statistics"]["viewCount"],
            video_count=self.data["statistics"]["videoCount"],
            privacy_status=self.data["status"]["privacyStatus"],
            branding_keywords=self.data["brandingSettings"]["channel"]["keywords"],
        )

    def to_video(self):
        thumbnail_url = str(self.snippet["thumbnails"]["default"]["url"])

        return VideoModel(
            video_id=self.data["id"],
            channel_id=self.snippet["channelId"],
            video_category_id=self.snippet["categoryId"],
            etag=self.data["etag"],
            publish_date=self.snippet["publishedAt"],
            title=self.snippet["title"],
            description=self.snippet["description"],
            thumbnail_url=thumbnail_url,
            thumbnail_pic=_get_thumbnail_pic(thumbnail_url),
            tags=self.snippet["tags"],
            live_broadcast=self.snippet["liveBroadcastContent"],
            language=self.snippet["defaultLanguage"],
            duration=self.data["contentDetails"]["duration"],
            privacy_status=self.data["status"]["privacyStatus"],
            view_count=self.data["statistics"]["viewCount"],
            like_count=self.data["statistics"]["likeCount"],
            comment_count=self.data["statistics"]["commentCount"],
            embed_html=self.data["player"]["embedHtml"],
            topic_categories=self.data["topicDetails"]["topicCategories"],
            has_paid_product_placement=self.data["paidProductPlacementDetails"]["hasPaidProductPlacement"],
        )

    def to_playlist(self):
        thumbnail_url = str(self.snippet["thumbnails"]["default"]["url"])
        thumbnail_pic = requests.request("GET", thumbnail_url).content

        return PlaylistModel(
            playlist_id=self.data["id"],
            etag=self.data["etag"],
            title=self.snippet["title"],
            description=self.snippet["description"],
            thumbnail_url=thumbnail_url,
            thumbnail_pic=thumbnail_pic,
            privacy_status=self.data["status"]["privacyStatus"],
            item_count=self.data["contentDetails"]["itemCount"]
        )

    def to_video_category(self):
        return VideoCategoryModel(
            video_category_id=self.data["id"],
            etag=self.data["etag"],
            title=self.snippet["title"]
        )

    def to_playlist_item(self):
        return PlaylistItemModel(
            playlist_item_id=self.data["id"],
            video_id=self.snippet["resourceId"]["videoId"],
            playlist_id=self.snippet["playlistId"],
            etag=self.data["etag"],
            privacy_status=self.data["status"]["privacyStatus"]
        )

    def to_subscription(self):
        return SubscriptionModel(
            subscription_id=self.data["id"],
            channel_id=self.snippet["channelId"],
            etag=self.data["etag"]
        )
