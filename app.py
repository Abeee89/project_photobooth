from flask import Flask, render_template, Response, request, jsonify
import cv2
import numpy as np
import base64
from io import BytesIO
from PIL import Image, ImageDraw, ImageFilter
import json

app = Flask(__name__)

# Global variables
camera = None
current_effect = "none"

def initialize_camera():
    """Initialize camera capture"""
    global camera
    if camera is None:
        camera = cv2.VideoCapture(0)
        camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    return camera is not None

def apply_border_effect(frame, effect_type):
    """Apply different border and photo effects"""
    height, width = frame.shape[:2]
    
    if effect_type == "vintage":
        # Vintage sepia effect
        kernel = np.array([[0.272, 0.534, 0.131],
                          [0.349, 0.686, 0.168],
                          [0.393, 0.769, 0.189]])
        frame = cv2.transform(frame, kernel)
        
        # Add vintage border
        border_size = 20
        frame = cv2.copyMakeBorder(frame, border_size, border_size, 
                                 border_size, border_size, 
                                 cv2.BORDER_CONSTANT, value=(139, 121, 94))
        
    elif effect_type == "polaroid":
        # White polaroid border
        border_size = 30
        bottom_border = 80
        frame = cv2.copyMakeBorder(frame, border_size, bottom_border, 
                                 border_size, border_size, 
                                 cv2.BORDER_CONSTANT, value=(255, 255, 255))
        
        # Add shadow effect
        frame = cv2.GaussianBlur(frame, (3, 3), 0)
        
    elif effect_type == "neon":
        # Neon glow effect
        frame_blur = cv2.GaussianBlur(frame, (15, 15), 0)
        frame = cv2.addWeighted(frame, 0.7, frame_blur, 0.3, 0)
        
        # Neon border
        border_size = 15
        neon_color = (0, 255, 255)  # Cyan neon
        frame = cv2.copyMakeBorder(frame, border_size, border_size, 
                                 border_size, border_size, 
                                 cv2.BORDER_CONSTANT, value=neon_color)
        
    elif effect_type == "film":
        # Film strip effect
        film_height = 40
        frame_with_film = np.zeros((height + 2*film_height, width, 3), dtype=np.uint8)
        frame_with_film[film_height:height+film_height, :] = frame
        
        # Add film perforations
        for i in range(0, width, 30):
            cv2.rectangle(frame_with_film, (i, 5), (i+15, 35), (0, 0, 0), -1)
            cv2.rectangle(frame_with_film, (i, height+film_height+5), 
                         (i+15, height+film_height+35), (0, 0, 0), -1)
        
        frame = frame_with_film
        
    elif effect_type == "sketch":
        # Pencil sketch effect
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray_blur = cv2.GaussianBlur(gray, (21, 21), 0)
        sketch = cv2.divide(gray, gray_blur, scale=255.0)
        frame = cv2.cvtColor(sketch, cv2.COLOR_GRAY2BGR)
        
        # Add sketch border
        border_size = 25
        frame = cv2.copyMakeBorder(frame, border_size, border_size, 
                                 border_size, border_size, 
                                 cv2.BORDER_CONSTANT, value=(240, 240, 240))
    
    return frame

def generate_frames():
    """Generate video frames with effects"""
    global camera, current_effect
    
    if not initialize_camera():
        return
        
    while True:
        success, frame = camera.read()
        if not success:
            break
        
        # Flip frame horizontally for mirror effect
        frame = cv2.flip(frame, 1)
        
        # Apply selected effect
        if current_effect != "none":
            frame = apply_border_effect(frame, current_effect)
            
        # Encode frame as JPEG
        ret, buffer = cv2.imencode('.jpg', frame)
        if ret:
            frame_bytes = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/')
def index():
    """Main web interface"""
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    """Video streaming route"""
    return Response(generate_frames(),
                   mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/set_effect', methods=['POST'])
def set_effect():
    """Set the current photo effect"""
    global current_effect
    data = request.get_json()
    current_effect = data.get('effect', 'none')
    return jsonify({'status': 'success', 'effect': current_effect})

@app.route('/capture_photo', methods=['POST'])
def capture_photo():
    """Capture and return photo with current effect"""
    global camera, current_effect
    
    if not initialize_camera():
        return jsonify({'error': 'Camera not available'}), 500
        
    success, frame = camera.read()
    if not success:
        return jsonify({'error': 'Failed to capture frame'}), 500
        
    # Flip frame horizontally
    frame = cv2.flip(frame, 1)
    
    # Apply current effect
    if current_effect != "none":
        frame = apply_border_effect(frame, current_effect)
    
    # Convert to base64 for web transmission
    ret, buffer = cv2.imencode('.jpg', frame)
    if ret:
        img_base64 = base64.b64encode(buffer).decode('utf-8')
        return jsonify({
            'status': 'success',
            'image': f'data:image/jpeg;base64,{img_base64}',
            'effect': current_effect
        })
    else:
        return jsonify({'error': 'Failed to encode image'}), 500

if __name__ == '__main__':
    try:
        print("Starting Camera Detection Web App...")
        print("Open http://127.0.0.1:5000 in your browser")
        app.run(debug=True, host='127.0.0.1', port=5000)
    except KeyboardInterrupt:
        print("\nShutting down...")
    finally:
        if camera:
            camera.release()
        cv2.destroyAllWindows()