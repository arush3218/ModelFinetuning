import pytesseract
from PIL import Image
import os

# Set Tesseract path (update if needed)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def extract_text_from_image(image_path):
    """Extract text from an image using Tesseract OCR"""
    try:
        # Open the image
        img = Image.open(image_path)
        
        # Extract text
        text = pytesseract.image_to_string(img)
        
        return text
    except Exception as e:
        return f"Error: {str(e)}"

def extract_text_with_details(image_path):
    """Extract text with bounding box coordinates and confidence scores"""
    try:
        img = Image.open(image_path)
        
        # Get detailed OCR data
        data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
        
        # Filter out empty text
        results = []
        for i in range(len(data['text'])):
            if int(data['conf'][i]) > 0:  # confidence > 0
                results.append({
                    'text': data['text'][i],
                    'confidence': data['conf'][i],
                    'left': data['left'][i],
                    'top': data['top'][i],
                    'width': data['width'][i],
                    'height': data['height'][i]
                })
        
        return results
    except Exception as e:
        return f"Error: {str(e)}"

def main():
    # Example usage
    print("=== Simple OCR Program ===\n")
    
    # Get image path from user
    image_path = input("Enter the path to your image file: ").strip()
    
    if not os.path.exists(image_path):
        print(f"Error: File '{image_path}' not found!")
        return
    
    print("\n--- Extracting Text ---")
    text = extract_text_from_image(image_path)
    print(text)
    
    # Ask if user wants detailed analysis
    choice = input("\nWant to see detailed analysis with confidence scores? (y/n): ").strip().lower()
    
    if choice == 'y':
        print("\n--- Detailed Analysis ---")
        details = extract_text_with_details(image_path)
        if isinstance(details, str):
            print(details)
        else:
            for item in details:
                if item['text'].strip():
                    print(f"Text: '{item['text']}' | Confidence: {item['confidence']}% | Position: ({item['left']}, {item['top']})")

if __name__ == "__main__":
    main()
