--Fact Table create
CREATE TABLE fact_spotify_streams AS
SELECT
    spotify_track_uri AS spotify_track_id,  
    ts,                                     
    played_date,
    played_time,
    minutes_played,
    platform,
    shuffle,
    skipped,
    reason_start,
    reason_end
FROM
    spotify_analytics_db.spotify_cleaned_data;

--1. Most Played Tracks
SELECT
    track_name,
    artist_name,
    count(*) as total_play,
    sum(minutes_played) as total_minutes_played
FROM
    spotify_cleaned_data
group by track_name, artist_name
order by total_minutes_played desc;

--2. Most Played Platform
SELECT
    platform,
    count(*) as total_play,
    sum(minutes_played) as total_minutes_played
FROM
spotify_cleaned_data
group by 
    platform
order by total_minutes_played desc;

--3. Most Played Date
SELECT
case
    when dow(played_date) = 1 then 'Monday'
    when dow(played_date) = 2 then 'Tuesday'
    when dow(played_date) = 3 then 'wednesday'
    when dow(played_date) = 4 then 'Thursday'
    when dow(played_date) = 5 then 'Friday'
    when dow(played_date) = 6 then 'Saturday'
    when dow(played_date) = 7 then 'Sunday'
    end day_name,
    count(*) as total_play
FROM
spotify_cleaned_data
group by dow(played_date)
order by total_play desc;

--4. Most Skipped Percentage
SELECT
    skipped,
    count(*) as total_play,
    round(count(*) * 100.0 / sum(count(*)) over(), 2) as percentage
FROM
    spotify_cleaned_data
group by skipped;