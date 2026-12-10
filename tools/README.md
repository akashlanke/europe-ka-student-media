# Europe Ka Student - video and meme tools

Theme: navy #0C1A40 / #22409A, orange accent #FF7A3D, white text, Poppins font. Logo top-left in every video.

## Setup (fresh machine)
    pip install --break-system-packages kokoro-onnx soundfile pillow numpy
    mkdir -p ~/tts && cd ~/tts
    curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx && mv kokoro-v1.0.onnx kokoro.onnx
    curl -sSL -o voices.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
Fonts: /usr/share/fonts/truetype/google-fonts/Poppins-*.ttf

## Reels (1080x1920, Hindi voice hm_omega, original music bed)
- make.py: renderer (scenes, cards, rows, pills, progress bar, logo).
- make2_lib.py: build(make, CHUNKS, outname) adds Kokoro Hindi voiceover (Devanagari script) + music, times each element to its voice line.
- make3.py: example script (Erasmus Mundus). Copy it, change scenes and Hindi lines. `python3 make3.py preview` writes preview frames; `python3 make3.py` renders to ../build/.

## Memes (1080x1350, Playwright)
- m.js: HTML meme templates (chat, price card, split screen) with @europe_ka_student watermark.

## Publishing
Upload finished files to videos/ or memes/ on branch `media`; public URL is
https://raw.githubusercontent.com/akashlanke/europe-ka-student-media/media/<path>
Instagram images must be JPEG. Post only after Akash says yes.
