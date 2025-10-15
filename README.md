# Emotion Detection using YOLOv8

This project uses a YOLOv8 model to detect emotions from a live webcam feed. The model is trained to recognize eight different emotions: **Anger**, **Contempt**, **Disgust**, **Fear**, **Happy**, **Neutral**, **Sad**, and **Surprise**. 

## Project Description

The project consists of two main parts:

1.  **Model Training**: A Jupyter Notebook (`emotion-detection-model-training.ipynb`) that details the process of training a YOLOv8 model on the AffectNet dataset.
2.  **Deployment**: A Python script (`deployment.py`) that uses the trained model to perform real-time emotion detection from a webcam.

The notebook demonstrates the complete workflow, from setting up the environment and installing dependencies to training the model and evaluating its performance. The deployment script provides a practical application of the trained model, showcasing its ability to identify and label emotions in real-time video.

## Requirements

* Python 3
* `pip`

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/sherrytelli/emotion-detection-YOLO.git
    cd emotion-detection-YOLO
    ```

2.  **Create a Python virtual environment:**
    It is recommended to create a virtual environment to manage project dependencies.

    * **On macOS and Linux:**
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

    * **On Windows:**
        ```bash
        python -m venv venv
        .\venv\Scripts\activate
        ```

3.  **Install the necessary libraries:**
    With your virtual environment activated, install the required libraries using pip:
    ```bash
    pip install ultralytics opencv-python
    ```

## Usage

To run the emotion detection script, execute the `deployment.py` file:

```bash
python deployment.py
```

This will open a window displaying your webcam feed with bounding boxes and emotion labels around detected faces. To quit the application, press the 'q' key.

## Model
The trained model is saved as `best.pt`. This file is loaded by the `deployment.py` script for inference.

## Training
The `emotion-detection-model-training.ipynb` notebook provides a step-by-step guide to training the model. It covers:

* Installing the `ultralytics` library.
* Loading a pre-trained YOLO model.
* Training the model on the AffectNet dataset.
* Visualizing the training results, including the confusion matrix and performance curves.