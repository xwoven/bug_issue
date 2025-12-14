from openvino import Core

core = Core()
model_path = "https://github.com/xwoven/bug_issue/raw/main/bug/01-crash/model.onnx"
model = core.read_model(model_path)
core.compile_model(model, device_name="CPU")