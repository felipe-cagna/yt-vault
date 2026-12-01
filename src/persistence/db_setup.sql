CREATE TABLE IF NOT EXISTS channel(
    channel_id TEXT PRIMARY KEY,
    etag TEXT,
    title TEXT,
    description TEXT,
    custom_url TEXT,
    thumbnail_url TEXT,
    thumbnail_pic,
    country TEXT,
    subscribers TEXT,
    view_count TEXT,
    video_count TEXT,
    privacy_status TEXT,
    branding_keywords TEXT
);

CREATE TABLE IF NOT EXISTS video_category(
    video_category_id TEXT PRIMARY KEY,
    etag TEXT,
    title TEXT
);

CREATE TABLE IF NOT EXISTS video(
    video_id TEXT PRIMARY KEY,
    etag TEXT,
    publish_date TEXT,
    channel_id TEXT,
    title TEXT,
    description TEXT,
    thumbnail_url TEXT,
    thumbnail_pic,
    tags TEXT,
    category_id TEXT,
    live_broadcast TEXT,
    language TEXT,
    duration TEXT,
    privacy_status TEXT,
    view_count INTEGER,
    like_count INTEGER,
    comment_count INTEGER,
    embed_html TEXT,
    topic_categories TEXT,
    has_paid_product_placement INTEGER
);

CREATE TABLE IF NOT EXISTS playlist(
    playlist_id TEXT PRIMARY KEY,
    etag TEXT,
    title TEXT,
    description TEXT,
    thumbnail_url TEXT,
    thumbnail_pic,
    privacy_status TEXT,
    item_count INTEGER
);

CREATE TABLE IF NOT EXISTS playlist_item(
    playlist_item_id TEXT PRIMARY KEY,
    etag TEXT,
    video_id TEXT,
    playlist_id TEXT,
    privacy_status TEXT
);


CREATE TABLE IF NOT EXISTS subscription(
    subscription_id TEXT PRIMARY KEY,
    etag TEXT,
    channel_id TEXT
);
