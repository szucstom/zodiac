#!/usr/bin/env python3
"""
Simple test script to verify OCR functionality
This can be run independently to test if Tesseract is installed correctly
"""

import sys

def test_tesseract():
    """Test if Tesseract OCR is installed and accessible"""
    try:
        import pytesseract
        version = pytesseract.get_tesseract_version()
        print(f"✓ Tesseract OCR is installed: version {version}")
        return True
    except ImportError:
        print("✗ pytesseract module not found. Install it with: pip install pytesseract")
        return False
    except pytesseract.TesseractNotFoundError:
        print("✗ Tesseract OCR is not installed or not in PATH")
        print("\nInstallation instructions:")
        print("  Windows: https://github.com/UB-Mannheim/tesseract/wiki")
        print("  Linux: sudo apt install tesseract-ocr")
        print("  macOS: brew install tesseract")
        return False

def test_opencv():
    """Test if OpenCV is installed"""
    try:
        import cv2
        print(f"✓ OpenCV is installed: version {cv2.__version__}")
        return True
    except ImportError:
        print("✗ OpenCV not found. Install it with: pip install opencv-python")
        return False

def test_pillow():
    """Test if Pillow is installed"""
    try:
        from PIL import Image
        print(f"✓ Pillow (PIL) is installed: version {Image.__version__}")
        return True
    except ImportError:
        print("✗ Pillow not found. Install it with: pip install Pillow")
        return False

def test_other_dependencies():
    """Test other required dependencies"""
    deps = {
        'requests': 'requests',
        'openpyxl': 'openpyxl',
        'beautifulsoup4': 'bs4',
    }
    
    all_ok = True
    for name, module in deps.items():
        try:
            __import__(module)
            print(f"✓ {name} is installed")
        except ImportError:
            print(f"✗ {name} not found")
            all_ok = False
    
    return all_ok

def main():
    print("=" * 60)
    print("Library Book Search - Dependency Check")
    print("=" * 60)
    print()
    
    results = []
    
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
        results.append(True)
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} - Requires Python 3.8+")
        results.append(False)
    print()
    
    print("Checking core dependencies...")
    results.append(test_pillow())
    results.append(test_opencv())
    results.append(test_tesseract())
    print()
    
    print("Checking other dependencies...")
    results.append(test_other_dependencies())
    print()
    
    print("=" * 60)
    if all(results):
        print("✓ All dependencies are installed correctly!")
        print("You can run the application with: python library.py")
    else:
        print("✗ Some dependencies are missing.")
        print("Install missing dependencies with: pip install -r requirements.txt")
        print("Don't forget to install Tesseract OCR separately!")
    print("=" * 60)
    
    return 0 if all(results) else 1

if __name__ == "__main__":
    sys.exit(main())
