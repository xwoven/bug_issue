from openvino import Core

core = Core()
model_path = "/home/nanchang/xw/bug_issue/bug/01-crash/model.onnx"
model = core.read_model(model_path)
core.compile_model(model, device_name="CPU")