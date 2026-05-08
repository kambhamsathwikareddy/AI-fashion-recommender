# AI Fashion Recommender

This project is a simple web application that recommends outfit combinations based on the color detected from an uploaded image. The user can upload any fashion image, and the system analyzes the dominant color using OpenCV and gives matching fashion suggestions.

## Features

- Upload outfit images
- Detect dominant color from the image
- Recommend matching outfit combinations
- Simple and clean user interface
- Built using FastAPI and OpenCV

## Technologies Used

- Python
- FastAPI
- OpenCV
- NumPy
- HTML
- CSS

## How to Run

Open terminal and run:

```bash
py -3.11 -m uvicorn main:app --reload
```

Then open:

```text
http://127.0.0.1:8000
```

## Future Improvements

- Better clothing color detection
- AI-based outfit recommendation system
- Multiple fashion suggestions
- Improved UI design
