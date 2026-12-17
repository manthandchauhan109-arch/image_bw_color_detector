# Image B/W or Color Detector

A lightweight web app built with Python, [Streamlit](https://streamlit.io/), [Pillow](https://python-pillow.org/), and [NumPy](https://numpy.org/) that detects whether an uploaded image is black and white (grayscale) or in color.

## Features

- Upload images in `png`, `jpg`, or `jpeg` format.
- Preview the uploaded image directly in the app.
- Checks RGB channels using NumPy (`r == g` and `g == b`) to determine if an image is grayscale or color.

## Project Structure

```text
image_bw_color_detector/
├── main.py            # Streamlit app and grayscale detection logic
├── requirements.txt   # Python dependencies
├── .gitignore         # Git ignore rules
└── README.md          # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/image_bw_color_detector.git
   cd image_bw_color_detector
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:
   ```bash
   streamlit run main.py
   ```
