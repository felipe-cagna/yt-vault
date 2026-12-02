CREATE TABLE IF NOT EXISTS channel(
    id TEXT PRIMARY KEY,
    etag TEXT NOT NULL,
    title TEXT NOT NULL,
    description TEXT,
    custom_url TEXT,
    thumbnail_url TEXT,
    thumbnail_pic BLOB,
    country TEXT,
    subscribers TEXT,
    view_count TEXT,
    video_count TEXT,
    privacy_status TEXT,
    branding_keywords TEXT
);

CREATE TABLE IF NOT EXISTS video_category(
    id TEXT PRIMARY KEY,
    etag TEXT NOT NULL,
    title TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS video(
    id TEXT PRIMARY KEY,
    channel_id TEXT NOT NULL,
    video_category_id TEXT,
    etag TEXT NOT NULL,
    publish_date TEXT,
    title TEXT NOT NULL,
    description TEXT,
    thumbnail_url TEXT,
    thumbnail_pic BLOB,
    tags TEXT,
    live_broadcast TEXT,
    language TEXT,
    duration TEXT,
    privacy_status TEXT,
    view_count INTEGER,
    like_count INTEGER,
    comment_count INTEGER,
    embed_html TEXT,
    topic_categories TEXT,
    has_paid_product_placement INTEGER,
    CONSTRAINT fk_channel
        FOREIGN KEY (channel_id)
        REFERENCES channel(id)
    CONSTRAINT fk_video_category
        FOREIGN KEY (video_category_id)
        REFERENCES video_category(id)
);

CREATE TABLE IF NOT EXISTS playlist_item(
    id TEXT PRIMARY KEY,
    video_id TEXT NOT NULL,
    playlist_id TEXT NOT NULL,
    etag TEXT NOT NULL,
    privacy_status TEXT,
    CONSTRAINT fk_video
        FOREIGN KEY (video_id)
        REFERENCES video(id)
    CONSTRAINT fk_playlist
        FOREIGN KEY (playlist_id)
        REFERENCES playlist(id)
);

CREATE TABLE IF NOT EXISTS playlist(
    id TEXT PRIMARY KEY,
    etag TEXT NOT NULL,
    title TEXT NOT NULL,
    description TEXT,
    thumbnail_url TEXT,
    thumbnail_pic BLOB,
    privacy_status TEXT,
    item_count INTEGER
);

CREATE TABLE IF NOT EXISTS subscription(
    id TEXT PRIMARY KEY,
    channel_id TEXT NOT NULL,
    etag TEXT NOT NULL,
    CONSTRAINT fk_channel_sub
        FOREIGN KEY (channel_id)
        REFERENCES channel(id)
);
