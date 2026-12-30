# EchoLearn

EchoLearn turns NCERT textbook pages into teacher-style audio lessons so visually impaired students can study independently.

## How it works
1. `pdf_to_images.py`: renders each PDF page as an image
2. `make_scripts.py`: a vision LLM (Gemini) reads each page image and writes a spoken, teacher-style explanation (equations spoken in words, figures described)
3. `make_audio.py`: converts each script to an MP3 with text-to-speech

## Setup
1. `python3 -m venv .venv` then `source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. Create a `.env` file containing `GEMINI_API_KEY=your_key`
4. Put an NCERT chapter PDF in `input/` (e.g. `ch01_real_numbers.pdf`)
5. Run the three scripts in order, each with the chapter name:
   `python pdf_to_images.py ch01_real_numbers`

NCERT books are not included in this repository.