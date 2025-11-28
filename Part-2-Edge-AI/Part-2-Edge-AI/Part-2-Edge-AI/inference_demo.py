import tensorflow as tf
import numpy as np
from PIL import Image

interpreter = tf.lite.Interpreter(model_path="recycling_model.tflite")
interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()

image = Image.open("test.jpg").resize((224,224))
image = np.array(image) / 255.0
image = image.reshape(1,224,224,3).astype(np.float32)

interpreter.set_tensor(input_details[0]['index'], image)
interpreter.invoke()
output = interpreter.get_tensor(output_details[0]['index'])

classes = ["Glass", "Metal", "Paper", "Plastic"]

print("Prediction:", classes[np.argmax(output)])
