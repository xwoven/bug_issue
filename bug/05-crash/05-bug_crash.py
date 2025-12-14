from openvino import Core
import os

# Use the local ONNX model in the same directory
model_path = os.path.join(os.path.dirname(__file__), "model.onnx")

core = Core()
model = core.read_model(model_path)
core.compile_model(model, device_name="CPU")



# import requests
# import os
# from openvino import Core

# url = "https://github.com/xwoven/bug_issue/raw/main/bug/05-crash/model.onnx"
# local_path = "model.onnx"


# if not os.path.exists(local_path):
#     r = requests.get(url)
#     with open(local_path, "wb") as f:
#         f.write(r.content)

# core = Core()
# model = core.read_model(local_path)
# core.compile_model(model, device_name="CPU")
