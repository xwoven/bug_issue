import os
from openvino.runtime import Core

# Path to the minimal ONNX model that triggers the bug
model_path = os.path.join(os.path.dirname(__file__), "model.onnx")

core = Core()
model = core.read_model(model_path)
# This will trigger the element type mismatch bug
core.compile_model(model, device_name="CPU")
