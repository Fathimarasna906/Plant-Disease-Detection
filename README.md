Plant Disease Detection Using Deep Learning

Project Overview

This project uses Deep Learning and Convolutional Neural Networks (CNN) to detect plant leaf diseases from images. The model is trained on plant leaf images and can predict the disease class of a given leaf image.

Features

- Automatic plant disease detection
- Image-based prediction
- Deep Learning CNN model
- User-friendly interface using Flask
- Fast and accurate results

Technologies Used

- Python
- TensorFlow / Keras
- NumPy
- OpenCV
- Matplotlib
- Flask

Dataset

Dataset used: PlantVillage Dataset

The dataset contains images of healthy and diseased plant leaves from multiple crop categories.

Model Architecture

- Convolutional Neural Network (CNN)
- Image Size: 256 x 256
- Activation Function: ReLU
- Output Layer: Softmax

Results

- Training Accuracy: 0.8304160833358765
- Validation Accuracy: 0.8025

Project Structure

Plant_Disease_Detection/

├── app.py

├── train.py

├── model.h5

├── requirements.txt

├── README.md

Installation

1. Clone the repository.
2. Install dependencies:

pip install -r requirements.txt

3. Run the application:

python app.py

Future Improvements

- Support more plant species
- Mobile application integration
- Real-time disease detection

Author

Fathima

Conclusion

This project demonstrates the application of Deep Learning in agriculture by identifying plant diseases from leaf images and helping farmers take timely action.