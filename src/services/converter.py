import requests
from models.models import *


def _get_thumbnail_pic(url: str):
    return requests.request("GET", url).content

def to_channel(data:dict):
    thumbnail_url = str(data["snippet"]["thumbnails"]["default"]["url"])

    return ChannelModel(
        channel_id=data["id"],
        etag=data["etag"],
        title=data["snippet"]["title"],
        description=data["snippet"]["description"],
        custom_url=data["snippet"]["customUrl"],
        thumbnail_url=thumbnail_url,
        thumbnail_pic=_get_thumbnail_pic(thumbnail_url),
        # country=data["snippet"]["country"],
        subscribers=data["statistics"]["subscriberCount"],
        view_count=data["statistics"]["viewCount"],
        video_count=data["statistics"]["videoCount"],
        privacy_status=data["status"]["privacyStatus"],
        # branding_keywords=data["brandingSettings"]["channel"]["keywords"],
    )

def to_video(data:dict):
    thumbnail_url = str(data["snippet"]["thumbnails"]["default"]["url"])

    return VideoModel(
        video_id=data["id"],
        channel_id=data["snippet"]["channelId"],
        video_category_id=data["snippet"]["categoryId"],
        etag=data["etag"],
        publish_date=data["snippet"]["publishedAt"],
        title=data["snippet"]["title"],
        description=data["snippet"]["description"],
        thumbnail_url=thumbnail_url,
        thumbnail_pic=_get_thumbnail_pic(thumbnail_url),
        tags=data["snippet"]["tags"],
        # live_broadcast=data["snippet"]["liveBroadcastContent"],
        # language=data["snippet"]["defaultLanguage"],
        duration=data["contentDetails"]["duration"],
        privacy_status=data["status"]["privacyStatus"],
        view_count=data["statistics"]["viewCount"],
        like_count=data["statistics"]["likeCount"],
        comment_count=data["statistics"]["commentCount"],
        embed_html=data["player"]["embedHtml"],
        # topic_categories=data["topicDetails"]["topicCategories"],
        has_paid_product_placement=data["paidProductPlacementDetails"]["hasPaidProductPlacement"],
    )

def to_playlist(data:dict):
    thumbnail_url = str(data["snippet"]["thumbnails"]["default"]["url"])
    thumbnail_pic = requests.request("GET", thumbnail_url).content

    return PlaylistModel(
        playlist_id=data["id"],
        etag=data["etag"],
        title=data["snippet"]["title"],
        description=data["snippet"]["description"],
        thumbnail_url=thumbnail_url,
        thumbnail_pic=thumbnail_pic,
        privacy_status=data["status"]["privacyStatus"],
        item_count=data["contentDetails"]["itemCount"]
    )

def to_video_category(data:dict):
    return VideoCategoryModel(
        video_category_id=data["id"],
        etag=data["etag"],
        title=data["snippet"]["title"]
    )

def to_playlist_item(data:dict):
    return PlaylistItemModel(
        playlist_item_id=data["id"],
        video_id=data["snippet"]["resourceId"]["videoId"],
        playlist_id=data["snippet"]["playlistId"],
        etag=data["etag"],
        privacy_status=data["status"]["privacyStatus"]
    )

def to_subscription(data:dict):
    return SubscriptionModel(
        subscription_id=data["id"],
        channel_id=data["snippet"]["resourceId"]["channelId"],
        etag=data["etag"]
    )
