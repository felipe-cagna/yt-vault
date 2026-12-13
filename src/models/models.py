class ChannelModel:
    def __init__(
            self,
            channel_id: str,
            etag: str,
            title: str,
            description: str,
            custom_url: str,
            thumbnail_url: str,
            thumbnail_pic,
            # country: str,
            subscribers: int,
            view_count: int,
            video_count: int,
            privacy_status: str,
            # branding_keywords: list[str]
    ):
        self.id = channel_id
        self.etag = etag
        self.title = title
        self.description = description
        self.custom_url = custom_url
        self.thumbnail_url = thumbnail_url
        self.thumbnail_pic = thumbnail_pic
        # self.country = country
        self.subscribers = subscribers
        self.view_count = view_count
        self.video_count = video_count
        self.privacy_status = privacy_status
        # self.branding_keywords = branding_keywords


class VideoCategoryModel:
    def __init__(
            self,
            video_category_id: str,
            etag: str,
            title: str
    ):
        self.id = video_category_id
        self.etag = etag
        self.title = title


class VideoModel:
    def __init__(
            self,
            video_id: str,
            channel_id: str,
            video_category_id: str,
            etag: str,
            publish_date: str,
            title: str,
            description: str,
            thumbnail_url: str,
            thumbnail_pic,
            tags: list[str],
            # live_broadcast: str,
            # language: str,
            duration: str,
            privacy_status: str,
            view_count: int,
            like_count: int,
            comment_count: int,
            embed_html: str,
            # topic_categories: list[str],
            has_paid_product_placement: bool
    ):
        self.id = video_id
        self.channel_id = channel_id
        self.video_category_id = video_category_id
        self.etag = etag
        self.publish_date = publish_date
        self.title = title
        self.description = description
        self.thumbnail_url = thumbnail_url
        self.thumbnail_pic = thumbnail_pic
        self.tags = tags
        # self.live_broadcast = live_broadcast
        # self.language = language
        self.duration = duration
        self.privacy_status = privacy_status
        self.view_count = view_count
        self.like_count = like_count
        self.comment_count = comment_count
        self.embed_html = embed_html
        # self.topic_categories = topic_categories
        self.has_paid_product_placement = has_paid_product_placement


class PlaylistItemModel:
    def __init__(
            self,
            playlist_item_id: str,
            video_id: str,
            playlist_id: str,
            etag: str,
            privacy_status: str
    ):
        self.id = playlist_item_id
        self.video_id = video_id
        self.playlist_id = playlist_id
        self.etag = etag
        self.privacy_status = privacy_status


class PlaylistModel:
    def __init__(
            self,
            playlist_id: str,
            etag: str,
            title: str,
            description: str,
            thumbnail_url: str,
            thumbnail_pic,
            privacy_status: str,
            item_count: int
    ):
        self.id = playlist_id
        self.etag = etag
        self.title = title
        self.description = description
        self.thumbnail_url = thumbnail_url
        self.thumbnail_pic = thumbnail_pic
        self.privacy_status = privacy_status
        self.item_count = item_count


class SubscriptionModel:
    def __init__(
            self,
            subscription_id: str,
            channel_id: str,
            etag: str,
    ):
        self.id = subscription_id
        self.channel_id = channel_id
        self.etag = etag
