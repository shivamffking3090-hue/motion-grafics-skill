# Live Internet Research (DuckDuckGo), Asset Discovery & MCP Setup

An elite motion designer never guesses what visual or logo belongs on screen—they **research live trends, verify authentic brand marks, and fetch real materials from the internet** before designing.

## 1. Zero-API Live Research with DuckDuckGo
When running in a local terminal/agent with internet access, use **DuckDuckGo** (requires zero API keys) to research which motion-graphics style fits a topic and to locate authentic logos, news clippings, and editorial photos:
```python
# Install once: pip install duckduckgo-search
from duckduckgo_search import DDGS

with DDGS() as ddgs:
    # 1. Research best motion-graphics visual metaphors for the topic
    trends = list(ddgs.text("Vox documentary motion graphics style examples 2026", max_results=5))
    # 2. Fetch authentic transparent brand logos or editorial photos
    imgs = list(ddgs.images("Apple logo transparent png OR svg", max_results=5))
```
- **When running inside Gemini:** Use Gemini's built-in **Web Search (`google:search`)**, **Image Fetching**, and **Studio Image Generation (`image_gen:generate_image`)** in parallel to gather both real-world references and custom studio cutouts automatically.

## 2. Recommended MCP Servers & Auto-Discovery
Offer and auto-configure these MCPs when running in local coding agents (Claude Code, Cursor, Codex, Gemini CLI):
- **Playwright MCP (`@playwright/mcp@latest`):** Visual browser automation to open Pinterest, Behance, Dribbble, or brand press kits, inspect layouts via screenshots, and download high-res licensed media.
- **Firecrawl MCP (`firecrawl-mcp`):** Scrape brand color palettes, font licenses (Fontshare, Open Foundry, Google Fonts), and live webpage screenshots for SaaS explainers.
- **LottieFiles MCP (`@lottiefiles/creator-mcp@latest`):** Search and pull lightweight vector micro-animations.
- **ElevenLabs MCP (`elevenlabs-mcp`):** Custom sound-effect generation and voiceover retakes.
- **Preview & QA Tools:** Always run `scripts/preview.mjs` (or Python contact-sheet renderer) to inspect a 15–24 panel grid of the entire video before running the final MP4 encode.
