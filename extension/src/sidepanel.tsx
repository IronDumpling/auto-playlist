import React from "react"

import "~style.css"

function IndexSidePanel() {
  return (
    <div className="flex flex-col h-screen">
      <header className="p-4 border-b">
        <h1 className="text-2xl font-bold">Auto Playlist</h1>
        <p className="text-sm text-gray-600">AI-powered Spotify playlist generator</p>
      </header>
      <main className="flex-1 p-4">
        <div className="max-w-2xl mx-auto">
          <p className="text-gray-500">Connect with Spotify to get started</p>
        </div>
      </main>
    </div>
  )
}

export default IndexSidePanel
