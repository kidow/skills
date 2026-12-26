# Save data and recovery

Treat local, cloud and imported saves as data. Bound size and collection lengths before allocation. Accept known schemas, IDs, ranges and supported versions. Keep object construction and scripts out of the reader. Write a new temporary file, validate it, then replace atomically where supported. Preserve a known-good generation through migration. A checksum detects corruption but cannot authorize rewards.

Use disposable copies to exercise truncation, unsupported versions, interrupted writes, no disk space and competing device revisions. Check recovery does not overwrite a newer save. Resolve account ownership before sync. Use [saving](../engineering/saves.md) and [service boundaries](../backend/services.md) for the actual project.
