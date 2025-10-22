from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/ping', methods=['GET'])
def ping():
    return jsonify({'status': 'AI Video Detector API running'})

@app.route('/analyze', methods=['POST'])
def analyze_video():
    if 'video' not in request.files:
        return jsonify({'error': 'No video uploaded'}), 400
    video = request.files['video']
    return jsonify({'message': f'Processing {video.filename}', 'confidence': '0.82 (simulated)'})

if __name__ == '__main__':
    app.run(debug=True)
