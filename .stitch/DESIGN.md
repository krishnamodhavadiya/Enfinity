# ENFINITY Design System

## 1. Vision & Atmosphere
- **Vibe**: Premium Streetwear, Editorial, Dark-first with optional Light Mode.
- **Atmosphere**: Brutalist but refined. Deep shadows, high contrast, and smooth micro-animations. Generous whitespace (80px+ section padding).

## 2. Color Palette

### Dark Mode (Default)
- **Primary (Black)**: `#0a0a0a` — Main backgrounds
- **Secondary (Charcoal)**: `#1a1a1a` — Sections and cards
- **Dark Surface**: `#111111` — Products section, footer
- **Text (White)**: `#ffffff` — High emphasis
- **Text (Muted)**: `#888888` — Subtexts and secondary info
- **Border**: `rgba(255,255,255,0.08)` — Subtle dividers

### Light Mode (Toggle)
- **Primary (White)**: `#ffffff` — Main backgrounds
- **Secondary (Off-White)**: `#f0f0f0` — Sections and cards
- **Light Surface**: `#fafafa` — Products section, footer
- **Text (Black)**: `#0a0a0a` — High emphasis
- **Text (Muted)**: `#555555` — Subtexts and secondary info
- **Border**: `rgba(10,10,10,0.12)` — Subtle dividers

### Shared
- **Accent (Crimson Dark)**: `#8B1A1A` — Announcement bar, tags
- **Accent (Crimson Bright)**: `#C0392B` — Eyebrows, icons, hovers
- **Neutral (Taupe)**: `#5c4f42` — Product colorways

## 3. Typography
- **Display**: `Bebas Neue` — Bold, all-caps for all H1 and H2 headlines
- **Sans**: `Inter` — Clean, professional for body copy and UI (weights: 300, 400, 500, 600, 700)
- **Serif**: `Playfair Display` — Editorial touches (italic, bold)

## 4. Components

### Buttons
- **Sharp corners**: 2px border-radius
- **Dark mode**: Primary = white bg + black text | Ghost = white outline
- **Light mode**: Primary = black bg + white text | Ghost = black outline
- **Hover states**: Subtle lift (`translateY(-1px)`) + shadow

### Navigation
- Sticky, dark/light glassmorphism (`backdrop-filter: blur(16px)`)
- Centered logo: ENFINITY + ∞ symbol in crimson
- Theme toggle button (moon ☾ / sun ☀) on far right
- Scroll-aware: changes opacity on scroll

### Cards (Products / Collections)
- Minimalist, hover zoom effects (scale 1.04–1.06)
- Product hover: reveals "Quick Add" button overlay
- 3/4 aspect ratio for product images

### Announcement Bar
- Crimson background, scrolling marquee animation
- Text: "FREE SHIPPING ∞ NEW ARRIVALS ∞ BUILT WITHOUT LIMITS™"

## 5. Page Sections
1. Announcement Bar
2. Sticky Nav (with theme toggle)
3. Hero — full viewport, parallax image, animated title
4. Category Pills — horizontal scroll
5. Feature Split — The Snap Series (image left, copy right)
6. New Arrivals — 4-column product grid
7. Brand Marquee — oversized scrolling text
8. Editorial Full-Bleed — large image with overlay text
9. Collections Showcase — asymmetric 3-column grid
10. Newsletter — email capture
11. Footer — 4-column grid

## 6. Design System Notes for Stitch Generation
- **Default**: Dark mode with `#0a0a0a` background
- **Font**: `Bebas Neue` for all H1/H2; `Inter` for body
- **Crimson accent**: `#C0392B` on eyebrows, icons, separators
- **Infinity symbol (∞)**: Use as brand marker and separator
- **Light mode toggle**: Place a ☾/☀ icon button in the nav far right
