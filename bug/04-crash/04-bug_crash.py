from openvino import Core

core = Core()
model_path = "/home/nanchang/xw/bug_issue/bug/04-crash/model.onnx"
model = core.read_model(model_path)
core.compile_model(model, device_name="CPU")



# import requests
# import os
# from openvino import Core

# url = "https://github.com/xwoven/bug_issue/raw/main/bug/04-crash/model.onnx"
# local_path = "model.onnx"


# if not os.path.exists(local_path):
#     r = requests.get(url)
#     with open(local_path, "wb") as f:
#         f.write(r.content)

# core = Core()
# model = core.read_model(local_path)
# core.compile_model(model, device_name="CPU")