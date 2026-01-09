/**
 * Type definitions for the application
 */

export interface Track {
  id: string
  name: string
  artists: Array<{
    id: string
    name: string
  }>
  album: {
    id: string
    name: string
    images: Array<{
      url: string
      height: number
      width: number
    }>
  }
  duration_ms: number
  uri: string
}

export interface AudioFeatures {
  id: string
  tempo: number // BPM
  energy: number // 0.0 - 1.0
  valence: number // 0.0 - 1.0 (positivity)
  instrumentalness: number // 0.0 - 1.0
  danceability: number // 0.0 - 1.0
  acousticness: number // 0.0 - 1.0
}

export interface TrackWithFeatures extends Track {
  audio_features?: AudioFeatures
}

export interface Playlist {
  id: string
  name: string
  description?: string
  tracks: TrackWithFeatures[]
  total_duration_ms: number
  average_bpm?: number
}

export interface PlaylistRequest {
  prompt: string
  target_duration_minutes?: number
}

export interface PlaylistResponse {
  playlist: Playlist
  playlist_uri: string
}

export interface AuthResponse {
  access_token: string
  refresh_token: string
  expires_in: number
}

export interface UserProfile {
  id: string
  display_name: string
  email: string
  images?: Array<{
    url: string
  }>
}
