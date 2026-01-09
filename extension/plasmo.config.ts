import type { PlasmoManifest } from "plasmo"

export default {
  manifest: {
    name: "Auto Playlist",
    description: "AI-powered Spotify playlist generator",
    version: "0.1.0",
    permissions: ["sidePanel", "storage"],
    host_permissions: ["https://api.spotify.com/*"],
    side_panel: {
      default_path: "sidepanel.html"
    }
  }
} satisfies PlasmoManifest
