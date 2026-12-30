import sys, time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()                      # loads GEMINI_API_KEY from .env
client = genai.Client()            # finds the key automatically
MODEL = "gemini-3.7-flash"      # confirm the current Flash model name in AI Studio

SYSTEM_PROMPT = """You are a patient, friendly Class 10 mathematics teacher recording an audio lesson for a student who cannot see the textbook page. You will be given one page image from an NCERT textbook. Explain this page aloud, as a teacher would.

Rules:
1. Cover everything on the page, in order. Do not add facts, theorems, examples or numbers that are not on the page. You may rephrase, and add short plain-language explanations of what is already there.
2. Speak every mathematical symbol in words, for example: x squared, square root of 2, a divided by b, greater than or equal to. Never output LaTeX or symbols such as ^, the root sign, or fractions written with slashes.
3. For worked examples, go through each step slowly, saying what is being done and why.
4. For figures, tables or diagrams, say "In the book there is a figure showing...", describe it in words, then explain what it tells us.
5. For exercise questions, read each question clearly. Do not solve them unless the book gives the solution.
6. Use a warm spoken tone with short sentences. No bullet points, no markdown, no headings with symbols.
7. Refer to figures, examples and exercises by their printed numbers so the student can follow along with classmates.
8. If the page has very little content, say so briefly.

After the lesson, add a final line starting with "SUMMARY:" followed by one sentence summarising this page."""

chapter = sys.argv[1]
img_dir = Path("work") / chapter / "images"
txt_dir = Path("work") / chapter / "scripts"
txt_dir.mkdir(parents=True, exist_ok=True)

previous_summary = "This is the first page of the chapter."

for img in sorted(img_dir.glob("page_*.png")):
    script_file = txt_dir / f"{img.stem}.txt"
    summary_file = txt_dir / f"{img.stem}.sum"

    if script_file.exists():                     # already done, so skip (resume support)
        previous_summary = summary_file.read_text(encoding="utf-8")
        continue

    for attempt in range(5):                     # retry if we hit a rate limit
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=[
                    types.Part.from_bytes(data=img.read_bytes(), mime_type="image/png"),
                    f"Summary of the previous page: {previous_summary}\nNow explain this page.",
                ],
                config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
            )
            break
        except Exception as e:
            print(f"{img.name}: error ({e}). Waiting 60 seconds...")
            time.sleep(60)
    else:
        print("Giving up for now. Run the script again later to resume.")
        break

    script, _, summary = response.text.partition("SUMMARY:")
    script_file.write_text(script.strip(), encoding="utf-8")
    summary_file.write_text(summary.strip(), encoding="utf-8")
    previous_summary = summary.strip()
    print(f"Done {img.name}")
    time.sleep(6)                                # stay under the per-minute limit