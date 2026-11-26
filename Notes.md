## Requests
### My Channel
```python
request = youtube.channels().list(
    part="id,snippet,contentDetails,statistics,topicDetails,status,brandingSettings,contentOwnerDetails,localizations",
    mine=True
)
```
### Channels
```python
request = youtube.channels().list(
    part="id,snippet,contentDetails,statistics,topicDetails,status,brandingSettings,contentOwnerDetails,localizations",
    id="UCvPGx8qh8AkrFZW06tESvaA"
)
```

### PlaylistItems
```python
request = youtube.playlistItems().list(
    part="id,snippet,contentDetails,status",
    playlistId="PLahMkVi_2416WOAtcEfGV2aVEpClW6sXy"
)
```

### Playlists
```python
request = youtube.playlists().list(
    part="id,snippet,status,contentDetails,player,localizations",
    maxResults=25,
    mine=True
)
```

### Subscriptions
Request has pagination. It uses a `pageToken` to see next or previous *page*.
**Test `maxResults`. Apparently it only goes up to 50**
```python
request = youtube.subscriptions().list(
    part="id,snippet,contentDetails,subscriberSnippet",
    maxResults=150,
    mine=True,
    mySubscribers=True,
    pageToken="CAUQAA"
)
```

### VideoCategories
```python
request = youtube.videoCategories().list(
    part="id,snippet",
    hl="es",
    regionCode="ES"
)
```

### Videos
```python
request = youtube.videos().list(
    part="id,snippet,contentDetails,status,statistics,paidProductPlacementDetails,player,topicDetails,recordingDetails,liveStreamingDetails,brandPartner,localizations",
    id="JFMY5NxXDhw"
)
```

## Data
### Data Size
- **Size per unit(aprox.)**
  *(might be half of it)
  - channelList   = 2.5 kib
  - playlistItem  = 9 kib*
  - playlist      = 1.8 kib
  - subscription  = 5.2 kib*
  - videoCategory = 0.3 kib
  - video         = 20 kib*
- **Total Usage estimate(aprox.)**
  - channelList   = 150 x 2.5 kib -> 375 kib
  - playlistItem  = 600 x 9 kib* -> 5.4 mib
  - playlist      = 10 x 1.8 kib -> 18 kib
  - subscription  = 150 x 5.2 kib* -> 780 kib
  - videoCategory = 50 x 0.3 kib -> 150 kib
  - video         = 600 x 20 kib* -> 12 mib
  - TOTAL = 18.6 mib