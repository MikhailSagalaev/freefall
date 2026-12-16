# Freefall issue 272 – paired offline pilot

24 synthetic commands (12 paired intents). Windows x64, Python 3.12.10, CPU. Microsoft Irina Desktop and Zira Desktop, default speed. No user recordings. The prompts and JSONL results can be used to develop an independent scorer. This small, single-voice-per-language sample cannot establish quality on human speech or latency on Apple Silicon.

## Format

UTF-8 JSON Lines. Each results row repeats its prompt, id, language, canonical reference, and one critical slot. sha256 hashes just the mono signed 16-bit little-endian 24 kHz PCM payload, excluding the WAV header. Pair by id and digest. text is the raw transcript before command aliases. error is null on success. duration_ms measures audio duration. latency_ms measures a single warm transcription, including input resampling, excluding startup, VAD, planner and device latency. Backend order alternates by intent. No early transcription or streaming. Model-specific initialization and one silence warm-up happen before timing.

## Reproduce

Use the Freefall checkout at MikhailSagalaev/freefall commit 6151d825adbfd9359dee024acbdf912895807750 with both local-stt and gigaam extras installed. Select parakeet:v3 through freefall speech-model install and set FREEFALL_GIGAAM_DIR to the local sherpa-onnx-nemo-transducer-punct-giga-am-v4-ru-en-2026-11-28 export (SHA-256 e4221f872c942dd8b552df3c855eb7a7a01ab11893a0aceae7578bef2b5b2b23 for the release archive). No network is used during comparison.

Create a wav directory and run make.ps1 in PowerShell with the voices above. For other platforms copy that directory across or record your own id.wav files in the same format. Check hashes before comparing across machines. The two backends always consume identical bytes in a run. From this folder, with UTF-8 output, run python compare.py /path/to/freefall redirecting stdout to a fresh results.jsonl, then python score.py. Preserve the published results separately.

## Pilot results

|Language|Backend|Word edits / reference words|Exact commands|Literal slot matches|Median ms|
|---|---|---|---|---|---|
|RU|Parakeet v3|5/37|8/12|10/12|313.71|
|RU|GigaAM v4|5/37|9/12|9/12|178.43|
|EN|Parakeet v3|0/48|12/12|12/12|306.91|
|EN|GigaAM v4|0/48|12/12|12/12|151.39|

No failed requests. Word scoring uses case-folded Unicode words, ignores punctuation and equates ё and е. Canonical app spelling is intentionally strict. Russian transliterations count as errors even if a command parser could resolve them. For Russian app prompts the synthesis text is phonetic and the reference uses the product spelling. Ordinals and negations matched literally in this set. This is a sanity check, not a shipping recommendation. A paired Mac rerun is still needed.
