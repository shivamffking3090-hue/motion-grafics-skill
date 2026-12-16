# Autonomous Asset Sourcing & Image Integration Guide

Never ask the user to manually find images, icons, or props, and never draw crude geometric placeholders when a photorealistic object or real logo is needed. Always combine **AI Studio Asset Generation** + **Internet Image Fetching**.

## 1. Decision Matrix: Generate vs. Fetch
| Asset Type | Best Method | Prompt / Search Strategy |
|---|---|---|
| **3D Studio Props** (glass chess pieces, lightbulbs, briefcases, marble statues with laptops, taped keyboards, coins) | **AI Image Generation** (`image_gen:generate_image`) | Specify exact matching background color (`solid warm cream #F7F2EA`, `solid soft lavender #F3E8FF`, or `pure pitch black #08080A`), studio rim lighting, soft drop shadow, and `"no text"`. |
| **Real Brand Logos** (Apple, Spotify, Zara, YouTube, Instagram) | **Internet Fetch** (Web/Image Search, Brandfetch, Wikimedia SVG/PNG) | Search `"<brand> logo transparent png OR svg"` via image/web search; verify clean transparency and crisp edges. |
| **Editorial Photography & Cutouts** (crowds walking overhead, vintage newspapers, cityscapes, portraits) | **Internet Fetch** (Pexels, Pixabay, Unsplash, or Web Image Search) | Prefer high-res (`≥ 1080px`), zero-watermark photos. Use Pexels/Pixabay APIs or direct image fetch. |
| **Icons, Micro-Animations & Stickers** | **LottieFiles / Crisp Vector (SVG/Cairo)** | Use clean monochrome or duotone vector icons (`>= 2px` stroke) or Lottie JSON animations. |
| **Custom Fonts** | **Fontshare / Open Foundry / Google Fonts** | Always verify OFL/free commercial license. For Hindi/Devanagari, use `Noto Sans Devanagari` + `Noto Serif Devanagari` with HarfBuzz/libraqm shaping. |

## 2. Clean Compositing Rules (Anti-AI-Look Checklist)
- **Corner & Edge Cleanup:** Always feather cutout edges by `1–2 px` and strip any generator corner marks or harsh rectangular boxes so props blend seamlessly into the canvas.
- **Realistic Grounding Shadows:** Every cutout on a light (cream/lavender) canvas must cast a soft, directional drop shadow (`rgba(0,0,0,0.16–0.24)`, offset down-right, wide blur).
- **2.5D Depth-of-Field Layering:** Place one oversized, heavily blurred (`GaussianBlur radius 14–22`) foreground prop or petal in a corner moving 1.4× faster than the midground to create authentic cinema-lens parallax.
- **Film Grain Unification:** Apply a subtle animated monochromatic film grain (`±4 to ±6` luminance noise) across the final composite so generated images, fetched photos, and vector typography feel shot on the same lens.

## 3. Stock API Quick Reference (Optional Local `.env`)
- **Pexels:** `https://api.pexels.com/v1/search?query=<q>` (`Authorization: $PEXELS_API_KEY`)
- **Pixabay:** `https://pixabay.com/api/?key=$PIXABAY_API_KEY&q=<q>&image_type=photo`
- **Unsplash:** `https://api.unsplash.com/search/photos?query=<q>` (`Authorization: Client-ID $UNSPLASH_ACCESS_KEY`)
- **Freesound (SFX):** `https://freesound.org/apiv2/search/text/?query=<q>&filter=license:"Creative Commons 0"&token=$FREESOUND_API_KEY`
- Log every downloaded asset's source URL and license in `manifest.json`.
