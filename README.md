# CueCut Subtitle Check

**[Open the free browser checker](https://motsar95.github.io/cuecut-subtitle-check/)** · [Download ZIP](https://github.com/Motsar95/cuecut-subtitle-check/archive/refs/heads/main.zip)

Paste your captions or open an SRT or WebVTT file in the browser. Everything runs locally. You can also open `index.html` offline.

Find a quote split across two subtitles and catch captions that flash by too quickly. This small Python tool reads an existing SRT or WebVTT file locally. No packages, API token or account required.

**Starting from audio or video?** [Transcribe a recording with CueCut on Apify](https://apify.com/receptive_gentleness/cuecut-audio-video-transcriber?utm_source=github&utm_medium=readme&utm_campaign=subtitle_check). The hosted tool creates SRT, VTT, a transcript and a phrase report for $0.01 per started minute. It accepts direct HTTPS files up to 30 minutes and 150 MiB. We maintain both tools.

## Try the Python CLI

Download the repository ZIP and extract it. From that folder, using Python 3.9 or newer, run:

~~~sh
python check.py example.srt --find "the first"
~~~

| Caption | Text | Reading speed |
| --- | --- | --- |
| 1 | We can publish **the** | 9 characters/s |
| 2 | **first** draft this Friday. | 24 characters/s |

The JSON report flags caption 2 and finds one match from 1 to 4 seconds across captions 1–2. Adjust the timing in your editor or shorten the second caption.

## Review your own subtitles

~~~sh
python check.py interview.vtt --find "release date" --cps 16 > report.json
~~~

The default threshold is 18 visible characters per second. This is an editing aid. Match times span the entire captions, including any gap between adjacent cues. Search ignores punctuation and case and works best for languages that separate words with spaces.

Use UTF-8 files with blank lines between cues. Simple HTML tags are stripped. Complex styling, overlapping speakers and full WebVTT layout are outside the scope of this checker. Audio is never read or uploaded.

Run the tests with `python -B -m unittest`.
