from flask import Flask, render_template, request, jsonify
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os
from werkzeug.utils import secure_filename
from PIL import Image
import io
import base64

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Cat breeds - random examples (you can edit these later)
CAT_BREEDS = {
    0: {
        'name': 'Abyssinian Cat',
        'description': 'Known for their luxurious long fur and flat faces, Persian cats are calm and affectionate companions.',
        'characteristics': ['Long silky coat', 'Flat face', 'Large round eyes', 'Gentle personality']
    },
    1: {
        'name': 'Bengal Cat',
        'description': 'A wild-looking breed with beautiful spotted or marbled coats that resemble miniature leopards.',
        'characteristics': ['Spotted/marbled coat', 'Athletic build', 'Energetic', 'Highly intelligent']
    },
    2: {
        'name': 'Maine Coon Cat',
        'description': 'Elegant and vocal cats with striking blue almond-shaped eyes and color-point markings.',
        'characteristics': ['Blue eyes', 'Color-point pattern', 'Slender body', 'Very vocal']
    },
    3: {
        'name': 'Siamese Cat',
        'description': 'One of the largest domestic cat breeds, known for their gentle nature and impressive size.',
        'characteristics': ['Large size', 'Fluffy coat', 'Tufted ears', 'Friendly temperament']
    },
    4: {
        'name': 'Sphynx',
        'description': 'Beautiful cats with striking blue eyes, known for going limp when picked up, hence the name.',
        'characteristics': ['Blue eyes', 'Color-point pattern', 'Semi-long coat', 'Docile nature']
    }
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def load_and_prepare_image(image_path):
    """Load and prepare image for model inference"""
    try:
        # Load image
        img = image.load_img(image_path, target_size=(224, 224))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = img_array / 255.0  # Normalize
        return img_array
    except Exception as e:
        raise Exception(f"Error processing image: {str(e)}")

def get_image_preview(image_path):
    """Convert image to base64 for preview"""
    try:
        with open(image_path, 'rb') as img_file:
            return base64.b64encode(img_file.read()).decode('utf-8')
    except:
        return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/classify', methods=['POST'])
def classify():
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'File type not allowed. Please upload an image.'}), 400
        
        # Save uploaded file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Load model
        try:
            model = load_model('mobilenet_3march.h5')  # Make sure your model.h5 is in the same directory
        except FileNotFoundError:
            return jsonify({'error': 'Model file not found. Please ensure model.h5 is in the application directory.'}), 500
        except Exception as e:
            return jsonify({'error': f'Error loading model: {str(e)}'}), 500
        
        # Prepare image and make prediction
        img_array = load_and_prepare_image(filepath)
        predictions = model.predict(img_array)
        predicted_class = np.argmax(predictions[0])
        confidence = float(predictions[0][predicted_class]) * 100
        
        # Get breed information
        breed_info = CAT_BREEDS.get(predicted_class, {
            'name': 'Unknown Breed',
            'description': 'Unable to identify breed',
            'characteristics': []
        })
        
        # Get image preview
        preview = get_image_preview(filepath)
        
        # Prepare confidence scores for all classes
        all_predictions = [
            {
                'breed': CAT_BREEDS[i]['name'],
                'confidence': float(predictions[0][i]) * 100
            }
            for i in range(len(CAT_BREEDS))
        ]
        all_predictions.sort(key=lambda x: x['confidence'], reverse=True)
        
        # Clean up uploaded file
        try:
            os.remove(filepath)
        except:
            pass
        
        return jsonify({
            'success': True,
            'breed': breed_info['name'],
            'description': breed_info['description'],
            'characteristics': breed_info['characteristics'],
            'confidence': round(confidence, 2),
            'all_predictions': all_predictions,
            'preview': preview
        })
    
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'}), 500

@app.route('/api/health')
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
