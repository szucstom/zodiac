# 📸 OCR Book Cover Recognition - User Guide

## Quick Overview

The OCR (Optical Character Recognition) feature allows you to automatically extract book information from book cover photos, eliminating the need to manually type ISBN numbers.

---

## 🎯 How It Works

### Step-by-Step Process

1. **Click OCR Button**
   - Look for the "📷 OCR Felismerés" button on the left panel
   - Click it to start the OCR process

2. **Select Book Cover Image**
   - A file dialog will appear
   - Choose an image file of a book cover
   - Supported formats: PNG, JPG, JPEG, BMP, TIFF

3. **Wait for Processing**
   - A "Processing..." dialog appears (usually 2-5 seconds)
   - The app is analyzing the image and extracting text

4. **Automatic Results**
   - **If ISBN found**: Automatic search starts immediately
   - **If ISBN not found**: Extracted text is displayed for manual use

---

## 📊 What Happens Behind the Scenes

### Image Preprocessing
The application applies advanced image processing techniques:

```
Original Image
    ↓
Grayscale Conversion
    ↓
Noise Reduction (fastNlMeansDenoising)
    ↓
Binarization (Otsu's Thresholding)
    ↓
Morphological Operations (Dilation + Erosion)
    ↓
Ready for OCR
```

### Multi-Pass OCR
The app tries multiple OCR configurations:

1. **PSM 3**: Full page segmentation (for well-structured covers)
2. **PSM 6**: Single text block (for simple covers)
3. **PSM 11**: Sparse text detection (for artistic covers)
4. **Original**: Also processes the original grayscale

All results are combined for maximum accuracy!

### ISBN Detection
The app looks for:
- **ISBN-13**: 978-X-XXXX-XXXX-X or 979-X-XXXX-XXXX-X
- **ISBN-10**: X-XXXX-XXXX-X
- With or without hyphens/spaces

---

## 💡 Tips for Best Results

### ✅ DO:
- **Use good lighting** - Natural daylight is best
- **Take photos straight-on** - Avoid angles
- **Ensure ISBN is visible** - Usually on the back cover
- **Keep the image in focus** - Sharp images work best
- **Use high resolution** - The higher the better
- **Include the barcode area** - ISBN is usually near the barcode
- **Clean the book cover** - Remove dust or smudges

### ❌ DON'T:
- Take photos in dim lighting
- Use blurry or out-of-focus images
- Photograph at extreme angles
- Use very low resolution images
- Include too much background
- Photograph covers with heavy reflections

---

## 📱 Example Scenarios

### Scenario 1: Perfect Detection
```
✅ Clear photo → ISBN detected → Automatic search → Book found!
```
**What you see:**
- Processing dialog (2-3 seconds)
- "ISBN detected: 9781234567890"
- Automatic search starts
- Book details appear on left panel

### Scenario 2: Manual Extraction
```
⚠️ Unclear photo → No ISBN → Text displayed → Manual copy
```
**What you see:**
- Processing dialog (2-3 seconds)
- Window with all extracted text
- You can copy the ISBN manually
- Paste into search field

### Scenario 3: Tesseract Not Installed
```
❌ No Tesseract → Error message → Installation instructions
```
**What you see:**
- Error dialog
- Installation links for your platform
- Reference to setup_instructions.txt

---

## 🔧 Technical Requirements

### Required Software
- **Tesseract OCR Engine** (4.x or higher)
  - Must be installed separately
  - See installation instructions below

### Supported Languages
- Default: English
- Can be extended with Tesseract language packs
- Works best with Latin alphabet (English, German, French, etc.)

---

## 🚀 Installation Guide

### Windows
1. Download Tesseract installer:
   - https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer
3. Install to default location: `C:\Program Files\Tesseract-OCR`
4. The app will find it automatically

**If installed elsewhere:**
Edit `library.py` and add after imports:
```python
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\YOUR_PATH\tesseract.exe'
```

### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install tesseract-ocr
sudo apt install libtesseract-dev
```

### macOS
```bash
brew install tesseract
```

### Verify Installation
Run the dependency checker:
```bash
python test_ocr_example.py
```

---

## 🎨 Understanding the OCR Button

### Button Location
- **Where**: Left panel, below ISBN search field
- **Icon**: 📷 Camera emoji
- **Text**: "OCR Felismerés" (OCR Recognition in Hungarian)

### Button States
- **Active**: Click to upload image
- **Disabled**: Never disabled (checks Tesseract when clicked)

---

## 📖 Common Use Cases

### Use Case 1: Library Shopping
You're in a bookstore and want to know if you already own a book:
1. Take a photo of the back cover
2. Click OCR button in the app
3. Select the photo
4. If book is in your database, it will be highlighted green

### Use Case 2: Cataloging Your Collection
You have a stack of books to add to your database:
1. Take photos of all book covers
2. Process each photo with OCR
3. Click "Feltöltés" to save each book
4. Build your digital library quickly

### Use Case 3: Gift Shopping
Checking if a friend already owns a book:
1. Photo of the book
2. OCR extraction
3. Search results show publication details
4. Make informed gift decision

---

## 🔍 Troubleshooting

### Problem: "Tesseract not found" error
**Solution:**
- Install Tesseract OCR (see installation guide above)
- Make sure it's in your system PATH
- On Windows, restart the application after installing

### Problem: No text detected
**Solution:**
- Check image quality (focus, lighting)
- Try a different photo
- Ensure ISBN is visible in the image
- Try photographing the back cover instead

### Problem: Wrong ISBN detected
**Solution:**
- Verify the detected ISBN manually
- Take a clearer photo
- Check if there are multiple barcodes on the cover
- Use manual search if needed

### Problem: Processing takes too long
**Solution:**
- Reduce image size before uploading
- Close other heavy applications
- Normal processing time: 2-5 seconds
- If >10 seconds, restart the application

### Problem: Extracted text is gibberish
**Solution:**
- Image quality is too poor
- Try better lighting
- Ensure text is not obscured
- Use manual ISBN entry as fallback

---

## 📊 Performance Expectations

| Image Quality | ISBN Detection Rate | Processing Time |
|---------------|---------------------|-----------------|
| Excellent     | ~95%                | 2-3 seconds     |
| Good          | ~80%                | 3-4 seconds     |
| Average       | ~60%                | 4-5 seconds     |
| Poor          | ~30%                | 5+ seconds      |

---

## 🎯 Advanced Tips

### Tip 1: Batch Processing
Take photos of multiple books first, then process them all:
1. Photo all covers
2. Process each with OCR
3. Save to database in sequence

### Tip 2: Multiple Attempts
If first attempt fails:
1. Try different lighting
2. Try different angle
3. Try different cover (front vs back)
4. Zoom in on ISBN area only

### Tip 3: Pre-processing Photos
Before using OCR:
- Crop to just the book cover
- Adjust brightness/contrast
- Remove background distractions

### Tip 4: Hybrid Approach
Combine OCR with manual search:
1. Use OCR to extract text
2. If ISBN not found, look for title/author
3. Manually enter in search fields
4. Still faster than typing everything!

---

## 🔐 Privacy Note

All OCR processing happens **locally on your machine**:
- No images are uploaded to the internet
- No data is sent to external servers
- Your book collection stays private
- Tesseract OCR runs offline

Only the **book search** queries go online (to Google Books and OpenLibrary APIs).

---

## 📝 Summary

The OCR feature transforms your book cover photos into searchable data automatically. With proper lighting and clear photos, you can build your digital library in seconds instead of minutes!

**Key Benefits:**
- ✅ No manual ISBN typing
- ✅ Fast book cataloging
- ✅ Works offline (after Tesseract install)
- ✅ Privacy-friendly
- ✅ High accuracy with good images

**Remember:**
- Good photo = Good results
- Tesseract must be installed
- Processing takes 2-5 seconds
- Fallback to manual entry always available

---

Happy book hunting! 📚✨
