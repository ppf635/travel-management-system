---
name: 旅游业务管理系统
description: A warm, personal tourism management platform — the traveler's desk, not a corporate dashboard.
colors:
  primary: "oklch(55% 0.15 28)"
  primary-hover: "oklch(48% 0.17 28)"
  primary-active: "oklch(42% 0.18 28)"
  primary-light: "oklch(93% 0.025 28)"
  neutral-bg: "oklch(97% 0.005 85)"
  neutral-surface: "oklch(99.5% 0.002 85)"
  neutral-text: "oklch(22% 0.005 85)"
  neutral-text-secondary: "oklch(50% 0.008 85)"
  neutral-text-tertiary: "oklch(65% 0.006 85)"
  neutral-border: "oklch(88% 0.01 85)"
  neutral-border-light: "oklch(93% 0.008 85)"
  success: "oklch(55% 0.13 150)"
  warning: "oklch(65% 0.13 75)"
  danger: "oklch(55% 0.16 20)"
typography:
  display:
    fontFamily: "Noto Serif CJK SC, Source Han Serif SC, SimSun, serif"
    fontSize: "clamp(1.75rem, 4vw, 2.25rem)"
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: "-0.01em"
  headline:
    fontFamily: "system-ui, PingFang SC, Microsoft YaHei, Hiragino Sans GB, sans-serif"
    fontSize: "1.375rem"
    fontWeight: 600
    lineHeight: 1.35
  title:
    fontFamily: "system-ui, PingFang SC, Microsoft YaHei, Hiragino Sans GB, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 600
    lineHeight: 1.4
  body:
    fontFamily: "system-ui, PingFang SC, Microsoft YaHei, Hiragino Sans GB, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "system-ui, PingFang SC, Microsoft YaHei, Hiragino Sans GB, sans-serif"
    fontSize: "0.8125rem"
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: "0.02em"
rounded:
  sm: "4px"
  md: "8px"
  lg: "12px"
spacing:
  xs: "8px"
  sm: "12px"
  md: "16px"
  lg: "24px"
  xl: "32px"
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.neutral-surface}"
    rounded: "{rounded.sm}"
    padding: "10px 24px"
  button-primary-hover:
    backgroundColor: "{colors.primary-hover}"
  card:
    backgroundColor: "{colors.neutral-surface}"
    rounded: "{rounded.md}"
  tag-success:
    backgroundColor: "oklch(93% 0.03 150)"
    textColor: "{colors.success}"
    rounded: "{rounded.sm}"
    padding: "2px 10px"
  tag-warning:
    backgroundColor: "oklch(94% 0.04 75)"
    textColor: "{colors.warning}"
    rounded: "{rounded.sm}"
    padding: "2px 10px"
  tag-danger:
    backgroundColor: "oklch(93% 0.03 20)"
    textColor: "{colors.danger}"
    rounded: "{rounded.sm}"
    padding: "2px 10px"
---

# Design System: 旅游业务管理系统

## 1. Overview

**Creative North Star: "The Traveler's Desk"**

A well-appointed wooden desk in a small, trusted travel agency — warm, organized, personal. The interface should feel like sitting across from someone who knows their craft: papers laid out neatly, a pen at hand, the light warm and natural. Nothing cold, nothing rushed, nothing anonymous.

This is a product surface that serves two audiences: tourists browsing and applying for tours on the public portal, and agency staff processing applications, payments, and routes on the internal side. The design bridges both — warm and welcoming for tourists, clear and efficient for staff — but the emotional center of gravity is always the traveler's experience. The staff tools feel like the other side of the same desk.

The system explicitly rejects the cold efficiency of SaaS dashboards and the visual noise of travel-brochure marketing. It belongs to neither the tech-product nor the consumer-travel aesthetic lane. Instead, it draws from hospitality, print, and service design: paper textures, warm typography, quiet confidence.

**Key Characteristics:**
- Warm terracotta carries the brand; cool corporate blue is absent
- Sand-toned neutrals replace gray everywhere — the background itself feels human
- Serif display type for portal moments; clean sans for workhorse interfaces
- Paper-like shadows: soft, diffuse, grounded
- Zero decoration. Warmth lives in the materials — color temperature, type choice, spacing rhythm — not in illustration or ornament

## 2. Colors: The Terracotta & Sand Palette

A single committed accent carries 30-40% of the emotional weight of the surface. Warm sandy neutrals do the rest. Every neutral is tinted toward cream — there are no cold grays in this system.

### Primary
- **Terracotta** (oklch(55% 0.15 28)): Primary buttons, links, active nav items, focus rings, the portal logo. The one color tourists and staff both recognize as "this product." Used deliberately — not on every element, but on every surface that matters.
- **Deep Terracotta** (oklch(48% 0.17 28)): Hover states on primary buttons and links. Slightly more saturated and darker — the tactile "pressed" feel.
- **Pressed Terracotta** (oklch(42% 0.18 28)): Active/pressed states.
- **Terracotta Mist** (oklch(93% 0.025 28)): Selected row backgrounds, hover tints on cards, subtle accent washes. Applied sparingly.

### Neutral
- **Warm Sand** (oklch(97% 0.005 85)): Page backgrounds — both the admin shell and the portal. Replaces #f0f2f5 and #f5f7fa. The warmth is subtle but present.
- **Paper White** (oklch(99.5% 0.002 85)): Card surfaces, table headers, dialogs. Not pure white — a whisper of warmth.
- **Ink** (oklch(22% 0.005 85)): Primary text. Warm black, not neutral.
- **Stone** (oklch(50% 0.008 85)): Secondary text, descriptions, metadata, footer text.
- **Dust** (oklch(65% 0.006 85)): Placeholder text, disabled states, tertiary information.
- **Linen** (oklch(88% 0.01 85)): Borders, dividers, table lines. Visible but not aggressive.
- **Fine Linen** (oklch(93% 0.008 85)): Subtle dividers, card inner borders.

### Functional
- **Greenery** (oklch(55% 0.13 150)): Success tags ("已付", "已完成", "已公开"). Green with warmth — not neon, not cold.
- **Amber** (oklch(65% 0.13 75)): Warning tags ("未付", "待录入"). Gentle urgency, not alarm.
- **Cinnabar** (oklch(55% 0.16 20)): Danger tags ("已取消", "停用"), price displays, destructive actions. Close enough to terracotta to feel native, distinct enough to carry warning.

### Named Rules
**The One Accent Rule.** Terracotta is the only warm saturated color used deliberately across the surface. Greens, ambers, and reds are reserved for semantic status communication — never decoration. If terracotta appears, it means "this is interactive" or "this is us."

**The No-Cold-Gray Rule.** Every neutral in this system is tinted toward cream (hue ~85). Hex grays (#ccc, #999, #666, #f5f5f5) are prohibited. If a gray enters the palette, it must carry warmth.

## 3. Typography

**Display Font:** Noto Serif CJK SC (with Source Han Serif SC, SimSun fallback)
**Body Font:** System Chinese sans (PingFang SC, Microsoft YaHei, Hiragino Sans GB)

**Character:** The serif display adds warmth and a sense of craft — it evokes print, paper, and personal correspondence. The system sans body keeps data-dense screens readable and fast. The pairing says "thoughtful but practical."

### Hierarchy
- **Display** (600, clamp(1.75rem, 4vw, 2.25rem), 1.25): Portal hero headlines only. "探索精彩旅程" carries weight and warmth. Never used inside the admin shell.
- **Headline** (600, 1.375rem / 22px, 1.35): Page titles in the admin shell ("路线管理", "申请管理"). Bold enough to scan, not shouting.
- **Title** (600, 1.0625rem / 17px, 1.4): Card titles, dialog titles, section headers. The workhorse header.
- **Body** (400, 0.9375rem / 15px, 1.6): All body text, form labels, table cells, descriptions. Max line length 65-75ch on prose surfaces.
- **Label** (500, 0.8125rem / 13px, 1.4, 0.02em): Table column headers, tag text, metadata, footer. All-caps for English labels; 500 weight for Chinese.

### Named Rules
**The Serif Gate Rule.** The display serif (Noto Serif CJK SC) is used in exactly two places: the portal hero headline and the login page title. Everywhere else — admin pages, data tables, forms, cards, navigation — stays in system sans. The serif's rarity is its power.

## 4. Elevation

This system uses paper-like layering: cards and surfaces cast soft, diffuse shadows that mimic paper stacked on a desk. Shadows are ambient atmosphere, not structural hierarchy — every surface sits at roughly the same depth, with just enough lift to feel tactile.

There are no hard shadows, no deep z-stacks, no floating elements. The elevation vocabulary is deliberately narrow: one shadow for hover/active states, one for static cards, one for the sticky header. That's it.

### Shadow Vocabulary
- **Card Rest** (`box-shadow: 0 2px 8px rgba(0,0,0,0.06)`): Default card state, dialog surfaces, search bar panels.
- **Card Lift** (`box-shadow: 0 4px 16px rgba(0,0,0,0.08)`): Hover state on interactive cards, open dropdowns, the sticky portal header.
- **Card Press** (`box-shadow: 0 1px 4px rgba(0,0,0,0.06)`): Active/pressed card state. Sits closer to the desk — flatter, quieter.

### Named Rules
**The Flat-By-Default Rule.** Static surfaces carry no shadow. Cards on a neutral background already separate through color contrast — adding a shadow by default is redundant. Shadows appear only on interaction (hover, focus, active) and on the sticky header (functional, not decorative).

## 5. Components

### Buttons
- **Shape:** Gently rounded (4px radius). Not pill, not sharp.
- **Primary:** Terracotta fill, Paper White text, 10px 24px padding. Weight 500. The primary action on any given screen.
- **Hover / Focus:** Deep Terracotta fill. Focus adds a 2px Terracotta ring at 40% opacity with 2px offset.
- **Secondary / Default:** Linen border on transparent background, Ink text. Hover: Terracotta Mist background, Terracotta border.
- **Text / Ghost:** No border, no background. Ink text at rest; Terracotta text on hover. Used in nav links and inline actions.

### Tags / Chips
- **Shape:** 4px radius, compact (2px 10px padding).
- **Success:** Greenery text on a tinted Greenery background at ~10% opacity.
- **Warning:** Amber text on a tinted Amber background.
- **Danger:** Cinnabar text on a tinted Cinnabar background.
- **Style:** Always the "light" variant — colored text on tinted background, never filled. Filled tags draw too much attention for a product surface.

### Cards
- **Corner Style:** Softly rounded (8px).
- **Background:** Paper White.
- **Shadow:** None at rest. Card Lift on hover (for interactive cards).
- **Border:** None. Color contrast between Paper White card and Warm Sand background is enough.
- **Internal Padding:** 20px (approximating the existing 20px pattern, formalized at the lg token).

### Inputs / Fields
- **Style:** 1px Linen border, Paper White background, 4px radius.
- **Focus:** Border shifts to Terracotta. A soft 0 0 0 2px Terracotta at 30% ring.
- **Error:** Border shifts to Cinnabar. Error message in Cinnabar, Label size.
- **Disabled:** Dust text, Fine Linen background.

### Tables
- **Style:** Linen borders (1px), Paper White header row, striped rows alternating Paper White and Warm Sand at 50% opacity.
- **Header:** Label typography (500 weight, 13px), Ink text.
- **Cell:** Body typography, Ink text. Secondary data in Stone.
- **Hover:** Row gets Terracotta Mist background on hover.

### Navigation
- **Admin Sidebar:** Warm Sand background, 1px Linen right border. Active item: Terracotta text, Terracotta Mist background. Inactive: Ink text. Hover: Terracotta Mist.
- **Portal Header:** Paper White background, Card Lift shadow, sticky. Logo in Terracotta, 600 weight, 18px. Nav links: Ink text, Terracotta on hover, no underline.

### Portal Tour Cards (Signature)
- **Shape:** 8px radius, Paper White background.
- **Rest:** Flat, no shadow.
- **Hover:** Card Lift shadow, translateY(-2px) on the card. The image (if present) doesn't lift — only the card does.
- **Price:** Cinnabar, Display weight (600), 22px. The single boldest piece of data on the card.
- **Action Button:** Primary Terracotta button, full width at bottom of card content.

## 6. Do's and Don'ts

### Do:
- **Do** use Terracotta as the single interactive accent. If it's clickable or it's us, it's Terracotta.
- **Do** use warm sand (oklch(97% 0.005 85)) for backgrounds instead of gray. The warmth is the brand.
- **Do** let cards breathe — 20px internal padding, 24px between cards. Density is the enemy of warmth.
- **Do** use the serif display font only in portal hero and login title. Rarity is its power.
- **Do** keep shadows soft and diffuse (blur ≥ 8px, opacity ≤ 0.08). If the shadow looks like a UI framework default, it's too hard.
- **Do** use semantic colors (Greenery, Amber, Cinnabar) only in tags and status indicators — never as decoration.
- **Do** lead with the portal's warmth and let the admin tools feel like the professional side of the same desk.

### Don't:
- **Don't** use generic SaaS white-label patterns: no blue-purple gradient heroes, no glass cards, no monospace font pairings, no dark-mode-by-default.
- **Don't** use cold grays (#f5f5f5, #ccc, #999, #666) anywhere. Every neutral carries warmth.
- **Don't** use Element Plus default blue (#409eff) as an accent. Terracotta replaces it throughout.
- **Don't** add decoration for decoration's sake. No travel clip art, no stock photography of beaches or landmarks, no gradient washes on cards.
- **Don't** use border-left or border-right greater than 1px as a colored accent stripe on cards, list items, or alerts. Use full borders, tinted backgrounds, or leading indicators instead.
- **Don't** use identical card grids with icon + heading + description repeated endlessly. Vary card content, break grids with text, or use a different layout for diversity.
- **Don't** nest cards inside cards. A card is a container; if you need sub-grouping, use a divider or a tinted section within the card.
- **Don't** animate layout properties (width, height, top, left). If something moves, use transform and opacity only.
