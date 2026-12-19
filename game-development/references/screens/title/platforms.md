# Device and platform entry

- **Desktop:** test keyboard-only navigation, mouse hover versus persistent focus, window resize, display change and safe resolution recovery. Offer quit when supported.
- **Controller and living room:** map the initiating device to its player. Verify readable distance, safe bounds and digital navigation. Handle controller loss, resume and account switching without transferring saves to the wrong player. Follow [XAG 112](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112).
- **Touch:** respect cutouts and system gestures. Use visible targets without hover. Cancel activation when a finger slides away. Resume correctly after calls, orientation changes and OS termination.
- **Web:** keep the first frame light. Unlock audio on an intentional gesture, handle rejected playback and keep navigation usable when silent. Test a background tab, focus loss, blocked storage and reopening. Respect [autoplay rules](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay) and [reduced motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/%40media/prefers-reduced-motion). Do not promise to close a browser tab the page cannot close.

Verify actual target builds. Record untested devices separately. Use platform-specific guidance and current submission requirements for release.
