#include <iostream>
#include <vector>
#include <string>
using namespace std;


struct Song {
    string title;
    string artist;
};


struct Playlist {
    string name;
    vector<Song> songs;
};


void displayPlaylists(const vector<Playlist>& playlists) {
    if (playlists.empty()) {
        cout << "No playlists available." << endl;
        return;
    }
    for (size_t i = 0; i < playlists.size(); ++i) {
        cout << i + 1 << ". " << playlists[i].name << " (" << playlists[i].songs.size() << " songs)" << endl;
    }
}


void displaySongs(const Playlist& playlist) {
    if (playlist.songs.empty()) {
        cout << "No songs in the playlist." << endl;
        return;
    }
    for (size_t i = 0; i < playlist.songs.size(); ++i) {
        cout << i + 1 << ". " << playlist.songs[i].title << " by " << playlist.songs[i].artist << endl;
    }
}


void createPlaylist(vector<Playlist>& playlists) {
    string name;
    cout << "Enter playlist name: ";
    cin.ignore();
    getline(cin, name);
    playlists.push_back(Playlist{name});
    cout << "Playlist '" << name << "' created successfully." << endl;
}


void addSongToPlaylist(vector<Playlist>& playlists) {
    if (playlists.empty()) {
        cout << "No playlists available. Create one first." << endl;
        return;
    }

    int playlistIndex;
    displayPlaylists(playlists);
    cout << "Select a playlist to add a song (Enter number): ";
    cin >> playlistIndex;
    if (playlistIndex < 1 || playlistIndex > playlists.size()) {
        cout << "Invalid playlist selection." << endl;
        return;
    }

    string title, artist;
    cout << "Enter song title: ";
    cin.ignore();
    getline(cin, title);
    cout << "Enter song artist: ";
    getline(cin, artist);

    playlists[playlistIndex - 1].songs.push_back(Song{title, artist});
    cout << "Song '" << title << "' by '" << artist << "' added to playlist '" << playlists[playlistIndex - 1].name << "'." << endl;
}


void updateSongInPlaylist(vector<Playlist>& playlists) {
    if (playlists.empty()) {
        cout << "No playlists available." << endl;
        return;
    }

    int playlistIndex;
    displayPlaylists(playlists);
    cout << "Select a playlist to update a song (Enter number): ";
    cin >> playlistIndex;
    if (playlistIndex < 1 || playlistIndex > playlists.size()) {
        cout << "Invalid playlist selection." << endl;
        return;
    }

    Playlist& selectedPlaylist = playlists[playlistIndex - 1];
    displaySongs(selectedPlaylist);
    
    int songIndex;
    cout << "Select a song to update (Enter number): ";
    cin >> songIndex;
    if (songIndex < 1 || songIndex > selectedPlaylist.songs.size()) {
        cout << "Invalid song selection." << endl;
        return;
    }

    string newTitle, newArtist;
    cout << "Enter new song title: ";
    cin.ignore();
    getline(cin, newTitle);
    cout << "Enter new song artist: ";
    getline(cin, newArtist);

    selectedPlaylist.songs[songIndex - 1] = Song{newTitle, newArtist};
    cout << "Song updated successfully." << endl;
}


void deleteSongFromPlaylist(vector<Playlist>& playlists) {
    if (playlists.empty()) {
        cout << "No playlists available." << endl;
        return;
    }

    int playlistIndex;
    displayPlaylists(playlists);
    cout << "Select a playlist to delete a song from (Enter number): ";
    cin >> playlistIndex;
    if (playlistIndex < 1 || playlistIndex > playlists.size()) {
        cout << "Invalid playlist selection." << endl;
        return;
    }

    Playlist& selectedPlaylist = playlists[playlistIndex - 1];
    displaySongs(selectedPlaylist);
    
    int songIndex;
    cout << "Select a song to delete (Enter number): ";
    cin >> songIndex;
    if (songIndex < 1 || songIndex > selectedPlaylist.songs.size()) {
        cout << "Invalid song selection." << endl;
        return;
    }

    selectedPlaylist.songs.erase(selectedPlaylist.songs.begin() + songIndex - 1);
    cout << "Song deleted successfully." << endl;
}


void deletePlaylist(vector<Playlist>& playlists) {
    if (playlists.empty()) {
        cout << "No playlists available." << endl;
        return;
    }

    int playlistIndex;
    displayPlaylists(playlists);
    cout << "Select a playlist to delete (Enter number): ";
    cin >> playlistIndex;
    if (playlistIndex < 1 || playlistIndex > playlists.size()) {
        cout << "Invalid playlist selection." << endl;
        return;
    }

    playlists.erase(playlists.begin() + playlistIndex - 1);
    cout << "Playlist deleted successfully." << endl;
}

int main() {
    vector<Playlist> playlists;
    int choice;

    do {
        cout << "\n-------------------------------- PLAYLIST SYSTEM ♫⋆｡♪ ₊˚♬ ﾟ. --------------------------------\n";
        cout << "1. Create Playlist\n";
        cout << "2. Add Song to Playlist\n";
        cout << "3. Update Song in Playlist\n";
        cout << "4. Delete Song from Playlist\n";
        cout << "5. Display Playlists\n";
        cout << "6. Delete Playlist\n";
        cout << "0. Exit\n";
        cout << "Enter your choice: ";
        cin >> choice;

        switch (choice) {
            case 1:
                createPlaylist(playlists);
                break;
            case 2:
                addSongToPlaylist(playlists);
                break;
            case 3:
                updateSongInPlaylist(playlists);
                break;
            case 4:
                deleteSongFromPlaylist(playlists);
                break;
            case 5:
                displayPlaylists(playlists);
                break;
            case 6:
                deletePlaylist(playlists);
                break;
            case 0:
                cout << "Exiting..." << endl;
                break;
            default:
                cout << "Invalid choice. Please try again." << endl;
        }
    } while (choice != 0);

    return 0;
}
