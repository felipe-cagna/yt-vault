class ChannelModel:
    def __init__(
            self,
            etag: str,
            channel_id: str,
            title: str,
            description: str,
            custom_url: str,
            thumbnail_url: str,
            thumbnail_pic,
            country: str,
            subscribers: int,
            view_count: int,
            video_count: int,
            privacy_status: str,
            branding_keywords: list[str]
    ):
        self.id = channel_id
        self.etag = etag
        self.title = title
        self.description = description
        self.custom_url = custom_url
        self.thumbnail_url = thumbnail_url
        self.thumbnail_pic = thumbnail_pic
        self.country = country
        self.subscribers = subscribers
        self.view_count = view_count
        self.video_count = video_count
        self.privacy_status = privacy_status
        self.branding_keywords = branding_keywords


class PlaylistItemModel:
    def __init__(
            self,
            etag: str,
            playlist_item_id: str,
            video_id: str,
            playlist_id: str,
            privacy_status: str
    ):
        self.id = playlist_item_id
        self.etag = etag
        self.video_id = video_id
        self.playlist_id = playlist_id
        self.privacy_status = privacy_status


class PlaylistModel:
    def __init__(
            self,
            etag: str,
            playlist_id: str,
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
            etag: str,
            subscription_id: str,
            channel_id: str
    ):
        self.id = subscription_id,
        self.etag = etag
        self.channel_id = channel_id


class VideoCategoryModel:
    def __init__(
            self,
            etag: str,
            video_category_id: str,
            title: str
    ):
        self.video_category_id = video_category_id,
        self.etag = etag
        self.title = title


class VideoModel:
    def __init__(
            self,
            etag: str,
            video_id: str,
            publish_date: str,
            channel_id: str,
            title: str,
            description: str,
            thumbnail_url: str,
            thumbnail_pic,
            tags: list[str],
            category_id: str,
            live_broadcast: str,
            language: str,
            duration: str,
            privacy_status: str,
            view_count: int,
            like_count: int,
            comment_count: int,
            embed_html: str,
            topic_categories: list[str],
            has_paid_product_placement: bool

    ):
        self.id = video_id
        self.etag = etag
        self.publish_date = publish_date
        self.channel_id = channel_id
        self.title = title
        self.description = description
        self.thumbnail_url = thumbnail_url
        self.thumbnail_pic = thumbnail_pic
        self.tags = tags
        self.category_id = category_id
        self.live_broadcast = live_broadcast
        self.language = language
        self.duration = duration
        self.privacy_status = privacy_status
        self.view_count = view_count
        self.like_count = like_count
        self.comment_count = comment_count
        self.embed_html = embed_html
        self.topic_categories = topic_categories
        self.has_paid_product_placement = has_paid_product_placement
