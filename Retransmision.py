# Requisitos: pip install flask opencv-python mss
from flask import Flask, Response, render_template_string
import cv2
import numpy as np
import mss

app = Flask(__name__)

HTML_PAGE = """
<html>
<head><title>Retransmisión de pantalla</title></head>
<body style='margin:0;background:#000;'>
<h2 style='color:white;text-align:center;'>Retransmisión de pantalla de PC</h2>
<img src="/video_feed" style="width:100vw;max-width:100%;height:auto;display:block;margin:auto;"/>
</body>
</html>
"""

def gen_frames():
	with mss.mss() as sct:
		monitor = sct.monitors[1]  # Pantalla principal
		while True:
			img = np.array(sct.grab(monitor))
			frame = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
			_, buffer = cv2.imencode('.jpg', frame, [int(cv2.IMWRITE_JPEG_QUALITY), 70])
			frame = buffer.tobytes()
			yield (b'--frame\r\n'
				   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/')
def index():
	return render_template_string(HTML_PAGE)

@app.route('/video_feed')
def video_feed():
	return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
	# Cambia host='0.0.0.0' para que sea accesible desde otros dispositivos en la red
	app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
