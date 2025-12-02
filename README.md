# OCR Program

A simple yet powerful OCR (Optical Character Recognition) program using Tesseract.

## Features

- Extract text from images
- Get detailed analysis with confidence scores
- Bounding box coordinates for detected text
- Support for multiple image formats (PNG, JPG, JPEG, etc.)

## Prerequisites

**Install Tesseract OCR:**
- **Windows**: Download from [Tesseract GitHub](https://github.com/UB-Mannheim/tesseract/wiki)
- **Mac**: `brew install tesseract`
- **Linux**: `sudo apt-get install tesseract-ocr`

## Installation

1. Clone the repository:
```bash
git clone git@github.com:arush3218/ModelFinetuning.git
cd ModelFinetuning
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Update Tesseract path in `ocr.py` (if needed):
```python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

## Usage

Run the program:
```bash
python ocr.py
```

Enter the path to your image when prompted, and the program will extract and display the text.

## Example

```
=== Simple OCR Program ===

Enter the path to your image file: ./sample.png

--- Extracting Text ---
Hello World!
This is a test image.

Want to see detailed analysis with confidence scores? (y/n): y

--- Detailed Analysis ---
Text: 'Hello' | Confidence: 96% | Position: (10, 20)
Text: 'World!' | Confidence: 94% | Position: (80, 20)
...
```

## Requirements

- Python 3.8+
- pytesseract
- Pillow
- Tesseract OCR engine

## License

MIT
