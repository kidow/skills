# Design and test a private server

Recheck current official guidance and preview the live template before use. A template link is an option, never permission to create a server.

| Purpose | Official starting point | Adaptation |
| --- | --- | --- |
| Limited testing after game verification | [Playtest guide](https://discord.com/blog/the-game-developer-playbook-part-one-getting-started-on-discord) · [template](https://discord.new/6amSfahyD7KK) | Separate tester discussion, build notes, known issues and confidential staff triage. |
| Public launch preparation | [Early access guide](https://discord.com/blog/the-game-developer-playbook-part-two-early-access-and-pre-launch) · [template](https://discord.new/DTvQAKumCjyj) | Keep development news, patch notes, feedback, bug reports, support and staff rooms. Remove unused social rooms from the proposed layout. |

[Server templates](https://support.discord.com/hc/en-us/articles/360041033511-Server-Templates) copy categories, ordinary channels, roles and permissions. Do not assume community-specific forum, announcement or stage types transfer. Check actual channel types and placement. Inspect and approve enabling Community separately when needed. Do not enable public discovery or distribute invites during setup.

## Permission plan

| Role | Access to verify | Explicit boundary |
| --- | --- | --- |
| Default member | Read rules, help and published updates. Discuss in chosen rooms. | No staff room, tester build, mass mentions or announcement posting. |
| Tester | Approved build discussion and test-only bug intake. | No moderation or invitation privileges by default. Remove access at test end. |
| Moderator | Reports, triage and agreed moderation actions. | No ownership, billing or unrestricted administration. |
| Staff | Assigned release drafts and private coordination. | Limit publishing to approved maintainers. |
| Integration | Only required channels and actions for its task. | No blanket administrator permission. |

Use [permission guidance](https://support.discord.com/hc/en-us/articles/206029707-Setting-Up-Permissions-FAQ). Compare category inheritance, channel overrides, role order and combined roles. Test visibility, history, sending, threads, attachments and invitation creation from the least privileged perspective using role previews or authorized test accounts. Verify denial as well as access. Check staff logs and private builds never leak to a default member. Record the role matrix, actual results and rollback in private project records. Stop on a mismatch.

Keep a small server compact. For cooperative games add opt-in group finding and voice rooms when staffed. For competitive games route cheating reports privately. Mark spoilers for story games. For creative games state fan-content and attribution rules. Split language rooms only with moderation coverage.
