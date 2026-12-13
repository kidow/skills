---
name: find-huggingface-model
description: Find and compare Hugging Face models for a task or device, especially local LLMs, GGUF and MLX variants, quantization and memory fit. Also covers embeddings, reranking, image generation and speech recognition. Use for requests like "내 맥에서 돌릴 한국어 코딩 모델 추천해줘" or "which model fits my GPU?" Skip general GitHub tool searches and deployment-only tasks.
---

# Hugging Face Model Finder

## Define the target

Identify the task, languages, target machine, runtime, latency or quality priorities, offline needs and licensing constraints. For chat, distinguish base and instruction models. Capture required context (input plus output), concurrency, tool use, structured output and vision needs. Ask only for missing information that materially changes eligibility. Use the user's language.

For local inference, read [hardware and memory](references/local-fit.md). Detect the current machine only when it is the target. Keep device information local. For a remote target use its supplied specs. Skip hardware probing for a model lookup.

## Discover candidates

Use the [Hub API](https://huggingface.co/docs/hub/en/api) or run these Python 3 examples from the skill directory. The helper searches public metadata and emits a JSON list. Substitute the relevant pipeline tag and model name.

```bash
python3 scripts/hub.py --task text-generation --sort createdAt
python3 scripts/hub.py --task text-generation --sort downloads
python3 scripts/hub.py Qwen --limit 5
```

- Compare recent releases with established models. Search known families and exact variant names separately. A name search can miss capabilities described only in model cards. Relax missing tags and consult official collections if results are thin.
- Deduplicate by model ID and group conversions by upstream checkpoint. Retain distinct fine-tunes. A recently uploaded conversion does not establish a recent base release.
- If the helper fails, try [Hub search](https://huggingface.co/models) and publisher pages. Report access errors separately from empty results. Never request credentials in chat.
- For many costly candidates, optionally use the available `typesafe-ai` skill and Jev to prioritize reading. Batch independent Noul questions on direct relevance and Score questions on evidence sufficiency per public excerpt. Keep private prompts and hardware details out. Separate confidence from answers. Verify primary evidence even for low scores. If unavailable, continue manually and disclose failed calls.

## Verify finalists

1. Link the publisher's model card and the exact runnable repository or file. Check the base model, revision, converter, completeness of shards, tokenizer, chat template and any required adapters or vision projector. An adapter alone needs its compatible base. Verify access gates, license and upstream conditions for the intended use. Flag unclear terms.
2. Verify architecture, format, quantization and platform against current documentation for the chosen runtime (e.g. Ollama, LM Studio, llama.cpp, MLX or vLLM). Confirm the actual runtime tag or filename. Do not infer compatibility from a file extension or substitute a Hub ID for a runtime alias.
3. Check the specific capabilities requested. For Korean coding agents, evaluate Korean instructions, code quality and tool calling separately. Cite benchmark sources and distinguish publisher claims from independent results. Compare only matching tasks, settings and metrics. Label base-model scores as proxies for quantized variants. Leave unverified speed or quality unknown.
4. For embeddings, verify language, dimensions, input limits and query/document prefixes. For rerankers, check pair length and ranking metrics. For image generation, check resolution, pipeline components and peak memory. For ASR, check language-specific word or character error rates and streaming support. Use task-specific evidence in place of LLM cache estimates.

## Recommend

Lead with the best verified fit and the main trade-off. Prioritize hard constraints, then task quality and usable headroom. Use popularity only to break ties. Compare up to 3–5 credible options when useful. If none qualify, identify the blocking requirement and label compromises explicitly.

| Model and artifact | Runtime / precision | Estimated peak at target workload | Fit | Evidence and limitation |
|---|---|---|---|---|
| Linked checkpoint and file | Verified backend and quant | GiB, context and parallelism | Likely / Tight / Insufficient / Unknown | Task result, source and caveat |

For local setup, provide a verified install or download command and a minimal launch command for the winner when identifiers and flags are confirmed. Cite runtime instructions and distinguish documented examples from locally tested commands. Otherwise link the exact files and explain what remains unverified. Discovery alone does not authorize downloading weights, accepting terms, installing software, or running model code.
