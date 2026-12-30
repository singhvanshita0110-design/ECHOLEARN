import sys, asyncio
from pathlib import Path
import edge_tts

VOICE = "en-IN-NeerjaNeural"     # Indian English female voice
chapter = sys.argv[1]
txt_dir = Path("work") / chapter / "scripts"
out_dir = Path("output") / chapter
out_dir.mkdir(parents=True, exist_ok=True)

async def main():
    for txt in sorted(txt_dir.glob("page_*.txt")):
        mp3 = out_dir / f"{txt.stem}.mp3"
        if mp3.exists():
            continue
        text = txt.read_text(encoding="utf-8")
        await edge_tts.Communicate(text, VOICE, rate="-5%").save(str(mp3))
        print("Audio:", mp3.name)

asyncio.run(main())