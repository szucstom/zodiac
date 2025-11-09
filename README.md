# Library Book Search Application with OCR

A Python desktop application for searching books by ISBN, author, or title with OCR (Optical Character Recognition) support for book cover recognition.

## Features

### 🔍 Search Functionality
- **ISBN Search**: Search books using ISBN-10 or ISBN-13 numbers
- **Author Search**: Find books by author name
- **Title Search**: Search by book title
- **Local Database Search**: Search within your saved book collection
- **Online Search**: Query Google Books API and OpenLibrary

### 📸 OCR Book Cover Recognition
- Upload book cover images
- Automatically extract ISBN from book covers
- Advanced image preprocessing for better text recognition
- Manual text extraction fallback when ISBN is not found

### 📊 Results Management
- Display search results in a sortable table
- Select individual results
- Highlight matching books already in your database
- Save books to local Excel database

### 🎨 Modern UI
- Clean, modern interface
- Dark/Light theme toggle
- Responsive design
- Book cover display

## Prerequisites

### System Requirements
- Python 3.8 or higher
- Tesseract OCR engine (for OCR functionality)

### Installing Tesseract OCR

#### Windows
1. Download the installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer and note the installation path (usually `C:\Program Files\Tesseract-OCR`)
3. Add Tesseract to your PATH or configure pytesseract in the code:
```python
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install tesseract-ocr
sudo apt install libtesseract-dev
```

#### macOS
```bash
brew install tesseract
```

## Installation

1. Clone or download this repository

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Application

```bash
python library.py
```

### ISBN Search
1. Enter an ISBN number (10 or 13 digits) in the left panel
2. Click "Keresés" (Search) or press Enter
3. View book details and cover image
4. Click "Feltöltés" (Upload) to save to database

### OCR Book Cover Recognition
1. Click the "📷 OCR Felismerés" button
2. Select a book cover image (PNG, JPG, BMP, TIFF)
3. Wait for OCR processing
4. If ISBN is detected, automatic search will start
5. If ISBN is not found, view extracted text for manual entry

### Author/Title Search
1. Enter author name and/or book title in the right panel
2. Toggle "Helyi keresés" (Local Search) to search in your database only
3. Click "Keresés" (Search)
4. Results appear in the table below
5. Books already in your database are highlighted in green

### Managing Your Library
- Search results are displayed in a table
- Right-click on entries for additional options
- Select books to save them to your local Excel database
- The database file `Könyvtár.xlsx` is created automatically

## File Structure

```
/workspace/
├── library.py           # Main application
├── requirements.txt     # Python dependencies
├── Könyvtár.xlsx       # Local book database (auto-generated)
└── README.md           # This file
```

## OCR Tips for Best Results

1. **Image Quality**: Use high-resolution, well-lit images
2. **Text Clarity**: Ensure the ISBN and text are clearly visible
3. **Angle**: Take photos straight-on, avoid tilted angles
4. **Contrast**: Good contrast between text and background helps
5. **Focus**: Make sure the image is in focus

## Dependencies

- `tkinter` - GUI framework (built-in with Python)
- `requests` - HTTP library for API calls
- `Pillow` - Image processing
- `openpyxl` - Excel file handling
- `beautifulsoup4` - HTML parsing
- `selenium` - Web automation (optional)
- `pytesseract` - OCR wrapper for Tesseract
- `opencv-python` - Advanced image processing

## API Sources

The application queries multiple sources for book information:
- **Google Books API**: Primary source for book metadata
- **OpenLibrary API**: Fallback source for additional results

## Troubleshooting

### OCR Not Working
- Ensure Tesseract is installed and accessible
- Check that the image file is valid and readable
- Try different image preprocessing if results are poor

### No Search Results
- Check your internet connection for online searches
- Verify the spelling of author/title
- Try searching with fewer terms
- Use ISBN search for most accurate results

### Database Issues
- Ensure you have write permissions in the application directory
- Check that the Excel file is not open in another program
- Delete `Könyvtár.xlsx` to start fresh if corrupted

## Language

The application interface is in Hungarian (Magyar), with the following key terms:
- **Keresés** = Search
- **Feltöltés** = Upload
- **Szerző** = Author
- **Könyv címe** = Book title
- **Kiadás éve** = Publication year
- **Helyi keresés** = Local search
- **OCR Felismerés** = OCR Recognition

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## License

This project is open-source and available for educational and personal use.
