from fastapi import FastAPI, File, UploadFile, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

import shutil
import cv2
import numpy as np
import os

app = FastAPI()

# Static folders
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# Templates
templates = Jinja2Templates(directory="templates")

# Create uploads folder
if not os.path.exists("uploads"):
    os.makedirs("uploads")


# Home Page
@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )


# Upload Route
@app.post("/upload", response_class=HTMLResponse)
def upload_image(request: Request, file: UploadFile = File(...)):

    # If no file selected
    if not file.filename:

        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "error": "Please select an image"
            }
        )

    # Save image
    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Read image
    image = cv2.imread(file_path)

    image = cv2.resize(image, (100, 100))

    # Convert image into pixels
    pixels = image.reshape((-1, 3))

    # Ignore bright white background
    filtered_pixels = []

    for pixel in pixels:

        b, g, r = pixel

        # remove near-white pixels
        if not (r > 200 and g > 200 and b > 200):
            filtered_pixels.append(pixel)

    filtered_pixels = np.array(filtered_pixels)

    average_color = np.mean(filtered_pixels, axis=0)

    average_color = average_color.astype(int)

    blue, green, red = average_color

    # Detect color
    if red > 150 and green > 150 and blue > 150:
        color_name = "White"

    elif red < 80 and green < 80 and blue < 80:
        color_name = "Black"

    elif red > green and red > blue:
        color_name = "Red"

    elif blue > red and blue > green:
        color_name = "Blue"

    elif green > red and green > blue:
        color_name = "Green"

    else:
        color_name = "Unknown"

    # Recommendations
    recommendations = {
        "Black": "White sneakers and blue jeans",
        "White": "Black jacket and denim jeans",
        "Red": "Black jeans and white shoes",
        "Blue": "White shirt and black jeans",
        "Green": "Beige pants and white sneakers",
        "Unknown": "Casual outfit recommendation"
    }

    recommendation = recommendations[color_name]

    # Return result page
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "filename": file.filename,
            "color": color_name,
            "recommendation": recommendation
        }
    )