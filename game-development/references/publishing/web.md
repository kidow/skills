# Web and itch.io

For a self-contained offline HTML handoff, inline required code and assets, move the file to a clean folder and open it directly with networking disabled. Test input, restart and a fresh reopen. Verify storage in the actual browser and delivery scheme. Provide a visible fallback or require a local server if origin restrictions affect modules, requests or saves. Record file and HTTP results separately.

For a hosted game, export into a clean directory with a known entry point. Serve over HTTP locally. Test from a non-root path, with an empty cache and with the previous build cached. Inspect missing assets, case, relative URLs, fonts, audio after interaction, MIME types, storage restrictions and focus. Confirm all dependencies are declared. Do not rely on opening a local file.

For [itch.io HTML5](https://itch.io/docs/creators/html5), package the contents with index.html at the ZIP root and include all required files. Unzip into an empty folder and repeat the start, play, outcome and restart test. Inspect embed dimensions, fullscreen, keyboard capture and mobile layout in an authorized preview.

For general hosting, verify HTTPS and actual asset URLs. Version static assets and publish references after the files exist. Check old tabs and [worker cache behavior](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerRegistration/updateViaCache) if used. Retain the last known bundle. Rehearse restoring it without invalidating newer saves. Verify the live URL independently after activation.
