# Model Fine-tuning Projects

This repository contains machine learning projects for OCR and image classification.

## Projects

### 1. OCR Program (`ocr.py`)
A simple yet powerful OCR (Optical Character Recognition) program using Tesseract.

### 2. CIFAR-10 Fine-tuning (`cifarTRY.py`)
Fine-tune ResNet18 on CIFAR-10 dataset using transfer learning.

#### Features
- Extract text from images
- Get detailed analysis with confidence scores
- Bounding box coordinates for detected text
- Support for multiple image formats (PNG, JPG, JPEG, etc.)

#### CIFAR-10 Fine-tuning Features
- Transfer learning with pretrained ResNet18
- ImageNet weights for better initialization
- Training on CIFAR-10 dataset (10 classes)
- Proper normalization for pretrained models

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

### OCR Program
```bash
python ocr.py
```
Enter the path to your image when prompted, and the program will extract and display the text.

### CIFAR-10 Fine-tuning
```bash
python cifarTRY.py
```
The script will download CIFAR-10 data (if needed) and train ResNet18 for 5 epochs.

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
- PyTorch 2.0+
- torchvision
- pytesseract
- Pillow
- Tesseract OCR engine (for OCR only)

## License

MIT
