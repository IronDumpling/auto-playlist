# Auto Playlist Extension

Chrome Extension built with Plasmo for generating AI-powered Spotify playlists.

## Setup

### Prerequisites

- Node.js 18+
- npm or yarn

### Installation

1. Install dependencies:
```bash
npm install
# or
yarn install
```

2. Create a `.env.local` file (optional):
```env
PLASMO_PUBLIC_API_URL=http://localhost:8000
```

### Development

Run the development server:
```bash
npm run dev
# or
yarn dev
```

This will:
- Build the extension in development mode
- Watch for file changes
- Provide a build output directory

### Building

Build for production:
```bash
npm run build
# or
yarn build
```

### Loading in Chrome

1. Open Chrome and navigate to `chrome://extensions/`
2. Enable "Developer mode"
3. Click "Load unpacked"
4. Select the `extension/build/chrome-mv3-dev` directory (or the production build directory)

### Project Structure

```
extension/
├── src/
│   ├── components/     # UI components
│   ├── hooks/          # React hooks for business logic
│   ├── lib/            # Utilities and API client
│   ├── types/          # TypeScript type definitions
│   ├── sidepanel.tsx   # Main side panel UI
│   └── popup.tsx       # Extension popup
├── assets/             # Icons and static assets
└── package.json
```
