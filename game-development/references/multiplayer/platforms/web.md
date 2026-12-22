# Browser multiplayer

Start with the game's [web deployment](../../platforms/web.md) and [session plan](../index.md). Choose a transport supported by the actual browser and engine export. Local same-device play can share one simulation without a network dependency.

## Two-client prototype

1. Launch two isolated browser profiles with separate storage and player identities against a local test service. Join one room and race to claim an item. Reject duplicate claims and compare the authoritative revision in each view.
2. For a server connection, evaluate [WebSocket](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket). Measure bufferedAmount, outstanding inbound work and message age. Bound queues, coalesce obsolete movement before sending and retain ordered results. The browser WebSocket API has no automatic receive backpressure.
3. If peer communication is needed, prototype [WebRTC data channels](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Using_data_channels). Define signaling, peer admission, direct and relay paths, channel readiness and message size limits. Test restricted networks before assuming direct connectivity. Estimate relay usage before requesting a service.
4. Listen for [visibility changes](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API). Clear held inputs and stop optional rendering while hidden. Let the session authority own deadlines because background tabs may stop animation callbacks. After resume, refresh state before accepting a new action.

## Acceptance

Reload during settlement, open a duplicate tab, switch away through a countdown and rejoin after expiry. Confirm one slot per active identity, a correct timer and no repeated reward. Test the actual deployment origin, secure transport, reverse proxy timeouts, cached old clients and permission denial if voice is present. Repeat in the supported browser families on separate devices. Distinguish a browser suspension from server latency in the trace.
