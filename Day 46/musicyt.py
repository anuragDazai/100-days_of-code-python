from ytmusicapi import YTMusic
from scrape import get_music_list


yt = YTMusic("Day 46\\browser.json")
playlist_name = input("Enter the name of the new playlist: ")
playlists = yt.get_library_playlists()
def new_playlist(name):
    if name in [playlist['title'] for playlist in playlists]:
        print(f"Playlist '{name}' already exists.")
    else:
        yt.create_playlist(title = name, description = "This is a new playlist created using YTMusicAPI.", privacy_status = "PRIVATE")
new_playlist(playlist_name)

def add_songs_to_playlist(playlist_name, songs):
    
    playlist_id = None
    for playlist in playlists: # from the list of the playlist we're iterating through all the playlist available.
        if playlist['title'] == playlist_name:
            playlist_id = playlist['playlistId'] # we are getting the playlist Id from the list info about all the lists.
            break

    if not playlist_id:
        print(f"Playlist '{playlist_name}' not found.")
        return

    video_ids = []
    for song in songs:
        search_results = yt.search(song, filter="songs") # returns a list of dictionaries containing information about the search results.
        if search_results:
            video_ids.append(search_results[0]['videoId']) # adding the first song form the list of dic of the search results.
        else:
            print(f"Song '{song}' not found on YouTube Music.")

    if video_ids: # checks if the list is not empty, if something inside then execute following.
        yt.add_playlist_items(playlist_id, video_ids) # it adds a list of songs to the playlist using the playlist id and the list of video ids, no need to individually add songs.
        print(f"Added {len(video_ids)} songs to the playlist '{playlist_name}'.")
    else:
        print("No songs were added to the playlist.")

music_list = get_music_list()
add_songs_to_playlist(playlist_name, music_list)