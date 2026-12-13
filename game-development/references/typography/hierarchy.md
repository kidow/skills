# Roles and type scale

Inventory only roles the game uses. Give each a stable style key. Bind screens to those keys through shared styles. Keep a small family set and justify exceptions by readability, language or approved identity.

Group roles by reading time. Separate logo artwork and world signs from headings, menu actions, body text, dialogue, subtitles, tooltip labels, chat, HUD counters, damage feedback and credits. Define which information must remain readable during movement.

For each key record the font file and version, real weight or axis values, size at the reference viewport, scale limits, line height, tracking, alignment, wrap or truncation policy, fallback order, effects and approved capture. Define the engine units and final on-screen size. Distinguish text size from button hit area.

Example: a resource row uses a flexible wrapping label and a trailing aligned value with room for its sign and unit. On a narrower display move the value below the label before reducing readability. Reuse the same value style in the shop and HUD. Check selected, disabled and focused states for reflow.
