# OriginaLayer Demo Media Instructions

## Generated MP4

The automated demo is available at `media/originalayer_demo.mp4`.

- Duration: 120 seconds
- Resolution: 1920 × 1080
- Frame rate: 30 fps
- Codec: H.264
- Audio: none required

The video is designed to remain understandable without narration.

## Regenerate the video

Run from the project root on a Windows machine with `ffmpeg` available:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\create_demo_video.ps1
```

The script recreates the static slide images and writes `media/originalayer_demo.mp4`. It does not install dependencies, start a server, or modify application logic.

## Browser slideshow fallback

The original no-video fallback remains available:

1. Open `media/demo_slides.html` directly in Chrome, Edge, Firefox, or Safari.
2. Press `F11` for fullscreen.
3. Reload the page or click **Restart** to begin from 0:00.
4. The seven slides advance automatically and finish at 2:00.
5. Press the spacebar to pause/resume. Use left/right arrow keys to inspect adjacent slides.

The source timing and content plan are documented in `media/demo_storyboard.md`.
