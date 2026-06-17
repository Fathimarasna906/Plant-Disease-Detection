from flask import Flask, request
import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np

app = Flask(__name__)

# Load trained model
model = tf.keras.models.load_model("model.h5")


class_names = [
     "Pepper__bell___Bacterial_spot",                                                                                            
     "Pepper__bell___healthy",                                                                                                      
     "Potato___Early_blight",                                                                                                       
     "Potato___healthy",                                                                                                            
     "Potato___Late_blight",                                                                                                        
     "Tomato_Bacterial_spot",                                                                                                       
     "Tomato_Early_blight",                                                                                                         
     "Tomato_healthy",                                                                                                              
     "Tomato_Late_blight",                                                                                                          
     "Tomato_Leaf_Mold",                                                                                                            
     "Tomato_Septoria_leaf_spot",                                                                                                   
     "Tomato_Spider_mites_Two_spotted_spider_mite",                                                                                 
     "Tomato__Target_Spot",                                                                                                         
     "Tomato__Tomato_mosaic_virus",                                                                                                 
     "Tomato__Tomato_YellowLeaf__Curl_Virus"                                                                                       

]

@app.route('/')
def home():
    return '''
    <h2>Plant Disease Detection</h2>
    <form action="/predict" method="post" enctype="multipart/form-data">
        <input type="file" name="file">
        <input type="submit" value="Predict">
    </form>
    '''

from PIL import Image

@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['file']

    img = Image.open(file.stream).convert("RGB")
    img = img.resize((256, 256))

    img = np.array(img)
    img = np.expand_dims(img, axis=0)
    img = img / 255.0

    prediction = model.predict(img)
    predicted_class = class_names[np.argmax(prediction)]

    return f"Prediction: {predicted_class}"
if __name__ == '__main__':
    app.run(debug=True)
