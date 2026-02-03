import os
from flask import Flask, redirect, render_template, request
from PIL import Image
import torchvision.transforms.functional as TF
import CNN
import numpy as np
import torch
import pandas as pd

# Ensure the paths to the CSV files are correct
disease_info_path = 'disease_info.csv'
supplement_info_path = 'supplement_info.csv'

# Check if the CSV files exist
if not os.path.exists(disease_info_path) or not os.path.exists(supplement_info_path):
    raise FileNotFoundError("One or both CSV files are missing. Ensure 'disease_info.csv' and 'supplement_info.csv' are in the same directory.")

# Load disease and supplement information
disease_info = pd.read_csv(disease_info_path, encoding='cp1252')
supplement_info = pd.read_csv(supplement_info_path, encoding='cp1252')

# Load the CNN model
model = CNN.CNN(39)
model_path = "C:/Users/LENOVO/Desktop/Plant-Disease-Detection-main/plant_disease_model_1_latest.pt"

# Check if the model file exists
if not os.path.exists(model_path):
    raise FileNotFoundError(f"Model file not found at {model_path}. Ensure the file exists.")

# Load the model weights
# Load the model weights safely
model.load_state_dict(torch.load(model_path, weights_only=True))

model.eval()

# Function for making predictions
def prediction(image_path):
    image = Image.open(image_path)
    image = image.resize((224, 224))
    input_data = TF.to_tensor(image).unsqueeze(0)  # Add batch dimension
    output = model(input_data)
    output = output.detach().numpy()
    index = np.argmax(output)
    return index

# Flask application setup
app = Flask(__name__)

# Ensure the static/uploads directory exists
UPLOAD_FOLDER = os.path.join('static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def home_page():
    return render_template('home.html')

@app.route('/contact')
def contact():
    return render_template('contact-us.html')

@app.route('/index')
def ai_engine_page():
    return render_template('index.html')

@app.route('/ulink')
def useful_links():
    return render_template('ulink.html')

@app.route('/mobile-device')
def mobile_device_detected_page():
    return render_template('mobile-device.html')

@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        image = request.files['image']
        if not image:
            return "No image uploaded!", 400
        filename = image.filename
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        image.save(file_path)
        pred = prediction(file_path)
        title = disease_info['disease_name'][pred]
        description = disease_info['description'][pred]
        prevent = disease_info['Possible Steps'][pred]
        image_url = disease_info['image_url'][pred]
        supplement_name = supplement_info['supplement name'][pred]
        supplement_image_url = supplement_info['supplement image'][pred]
        supplement_buy_link = supplement_info['buy link'][pred]
        return render_template(
            'submit.html',
            title=title,
            desc=description,
            prevent=prevent,
            image_url=image_url,
            pred=pred,
            sname=supplement_name,
            simage=supplement_image_url,
            buy_link=supplement_buy_link
        )
    return redirect('/')

@app.route('/market', methods=['GET', 'POST'])
def market():
    return render_template(
        'market.html',
        supplement_image=list(supplement_info['supplement image']),
        supplement_name=list(supplement_info['supplement name']),
        disease=list(disease_info['disease_name']),
        buy=list(supplement_info['buy link'])
    )

if __name__ == '__main__':
    app.run(debug=True)
import os
from flask import Flask, redirect, render_template, request
from PIL import Image
import torchvision.transforms.functional as TF
import CNN
import numpy as np
import torch
import pandas as pd

# Ensure the paths to the CSV files are correct
disease_info_path = 'disease_info.csv'
supplement_info_path = 'supplement_info.csv'

# Check if the CSV files exist
if not os.path.exists(disease_info_path) or not os.path.exists(supplement_info_path):
    raise FileNotFoundError("One or both CSV files are missing. Ensure 'disease_info.csv' and 'supplement_info.csv' are in the same directory.")

# Load disease and supplement information
disease_info = pd.read_csv(disease_info_path, encoding='cp1252')
supplement_info = pd.read_csv(supplement_info_path, encoding='cp1252')

# Load the CNN model
model = CNN.CNN(39)
model_path = "C:/Users/LENOVO/Desktop/Plant-Disease-Detection-main/plant_disease_model_1_latest.pt"

# Check if the model file exists
if not os.path.exists(model_path):
    raise FileNotFoundError(f"Model file not found at {model_path}. Ensure the file exists.")

# Load the model weights
model.load_state_dict(torch.load(model_path))
model.eval()

# Function for making predictions
def prediction(image_path):
    image = Image.open(image_path)
    image = image.resize((224, 224))
    input_data = TF.to_tensor(image).unsqueeze(0)  # Add batch dimension
    output = model(input_data)
    output = output.detach().numpy()
    index = np.argmax(output)
    return index

# Flask application setup
app = Flask(__name__)

# Ensure the static/uploads directory exists
UPLOAD_FOLDER = os.path.join('static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def home_page():
    return render_template('home.html')

@app.route('/contact')
def contact():
    return render_template('contact-us.html')

@app.route('/index')
def ai_engine_page():
    return render_template('index.html')

@app.route('/ulink')
def useful_links():
    return render_template('ulink.html')

@app.route('/mobile-device')
def mobile_device_detected_page():
    return render_template('mobile-device.html')

@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        image = request.files['image']
        if not image:
            return "No image uploaded!", 400
        filename = image.filename
        file_path = os.path.join(UPLOAD_FOLDER, filename)
        image.save(file_path)
        pred = prediction(file_path)
        title = disease_info['disease_name'][pred]
        description = disease_info['description'][pred]
        prevent = disease_info['Possible Steps'][pred]
        image_url = disease_info['image_url'][pred]
        supplement_name = supplement_info['supplement name'][pred]
        supplement_image_url = supplement_info['supplement image'][pred]
        supplement_buy_link = supplement_info['buy link'][pred]
        return render_template(
            'submit.html',
            title=title,
            desc=description,
            prevent=prevent,
            image_url=image_url,
            pred=pred,
            sname=supplement_name,
            simage=supplement_image_url,
            buy_link=supplement_buy_link
        )
    return redirect('/')

@app.route('/market', methods=['GET', 'POST'])
def market():
    return render_template(
        'market.html',
        supplement_image=list(supplement_info['supplement image']),
        supplement_name=list(supplement_info['supplement name']),
        disease=list(disease_info['disease_name']),
        buy=list(supplement_info['buy link'])
    )

if __name__ == '__main__':
    app.run(debug=True)
