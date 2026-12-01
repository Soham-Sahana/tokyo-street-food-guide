# Tokyo Street Food Guide & Interactive Map 🍜

A neo-brutalist Tokyo night street food expedition app, imported and generated with **Stitch** (`Street Food Guide Map` - Project ID: `13087219438932426968`) and built into a production-grade multi-page web application.

---

## 📱 Screens & Features Included

1. **Interactive Real Map (`index.html`)**:
   * **Live Leaflet Engine**: Custom Dark Matter CartoDB tiles with Tokyo coordinate centering (`35.6762° N, 139.6993° E`).
   * **Brutalist Pin Markers**: Interactive HTML pins with indices (`01`, `02`, `03`...) matching the Stitch design system.
   * **Tactical Radar Sweep**: Dynamic radar circle with quick-step filters (`0.3K`, `0.8K`, `1.5K`, `MAX`).
   * **Interactive Spotlight**: Live stall info, dynamic directions, bookmark toggle with `localStorage` persistence, and one-tap link into full stall dossiers.
   * **Real-time Filters**: `ALL ZONES`, `LATE NIGHT`, `OPEN PAST 2AM`.

2. **Top 10 Curated Spots (`top10.html`)**:
   * Curated ranking dossier for Tokyo's top 10 midnight stalls.
   * Price tiers (`$`, `$$`), review scores, must-order recommendations, opening hours, and location badges.
   * Dynamic bookmark button synced with `localStorage`.
   * Direct deep-link cards to individual stall dossiers (`detail.html?id=X`).

3. **Saved Bookmarks & Crawl Vault (`saved.html`)**:
   * **Generated in Stitch** using the project's design system tokens.
   * Real-time `localStorage` synchronization with `stalls.js`.
   * Dynamic stat ticker (`[ X INDEXED ]`), open/closed counts, and live estimated crawl distance calculation (`X.X KM`).
   * Instant stall removal and empty-state handling.
   * **Multi-stop Route Generator**: One-click generation of walking route waypoints in Google Maps.

4. **Curator Notes & Field Guide (`notes.html`)**:
   * **Generated in Stitch** matching neo-brutalist aesthetic tokens.
   * **Underground Street Rules**: Cash is King (Genkin Law), Otoshi table charge contract, One-Drink Minimum, and Anti-camping etiquette.
   * **Grill Decoder**: Visual comparison cards for *Shio* (Salt) vs *Tare* (Aged soy reduction).
   * **Tap-to-Speak Phrase Cheat Sheet**: One-tap clipboard copy with visual feedback toast (`COPIED!`).
   * **Interactive Tasting Logbook**: `+ LOG NEW STALL VISIT` modal with form persistence to record custom visits and reviews in `localStorage`.

5. **Dynamic Stall Dossier & Menu (`detail.html?id=X`)**:
   * Query-parameter driven view that dynamically loads any stall from `stalls.js`.
   * Heritage badges, master chef backstory, and high-contrast photography.
   * Interactive skewer ordering menu with real-time bill calculator (`updateQty`).
   * "Add to Crawl" toggle and Google Maps turn-by-turn directions.

---

## 🚀 Local Development

```bash
# Start development server
npm run dev

# Build for production
npm run build

# Preview production build locally
npm run preview
```

---

## 🌐 Instant Deployment Options

The project includes ready-to-deploy configs for all major platforms:

### 1. Vercel (Recommended - Zero Config)
Run the Vercel CLI from this directory:
```bash
npx vercel
```
Or push to GitHub and import the repo in the Vercel dashboard. Configuration is automatically picked up from [vercel.json](file:///c:/Users/OMEN/OneDrive/Desktop/Embarko%20AI%20app/vercel.json).

### 2. Netlify
Run the Netlify CLI:
```bash
npx netlify deploy --prod
```
Or import the repository in Netlify. Configuration is managed via [netlify.toml](file:///c:/Users/OMEN/OneDrive/Desktop/Embarko%20AI%20app/netlify.toml).

### 3. GitHub Pages
A pre-configured GitHub Actions workflow is included at [.github/workflows/deploy.yml](file:///c:/Users/OMEN/OneDrive/Desktop/Embarko%20AI%20app/.github/workflows/deploy.yml).
1. Push this project to a GitHub repository.
2. In **Repository Settings -> Pages**, set the source to **GitHub Actions**.
3. Pushes to `main` will build and deploy the app automatically!

### 4. Docker / Cloud Run / Container Platforms
Build and run the multi-stage production container:
```bash
docker build -t street-food-guide .
docker run -p 8080:80 street-food-guide
```
Tested with high-performance Alpine Nginx ([nginx.conf](file:///c:/Users/OMEN/OneDrive/Desktop/Embarko%20AI%20app/nginx.conf) and [Dockerfile](file:///c:/Users/OMEN/OneDrive/Desktop/Embarko%20AI%20app/Dockerfile)).
