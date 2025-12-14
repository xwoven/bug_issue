## bug title
[Bug]: Compilation Crash in CPU plugin does not support f64 for use with oneDNN.

## openvino verison
2025.4.0-20398-7a975177ff4-releases/2025/4

## OS verison
Ubuntu 22.04.3 LTS, kernel 6.5.0-18-generic x86_64

## device used for inference
CPU

## Framework
OpenVINO Python API (opset8)


## Model Used


## Issue description

When compiling a model with OpenVINO Python API on CPU, the following error occurs:

CPU plugin does not support f64 for use with oneDNN.

This happens even if the ONNX model is valid and can be loaded by other frameworks. The error prevents inference on CPU.

## Step-by-step reproduction
Install OpenVINO 2025.4.0 Python package.
Use the following script to download and load the ONNX model, then compile it for CPU:

Run python 03-bug_crash.py (or the above script).
Observe compile failure on CPU.

## Relevant log output
```
Traceback (most recent call last):
  File "/home/nanchang/xw/bug_issue/bug/03-crash/03-bug_crash.py", line 19, in <module>
    core.compile_model(model, device_name="CPU")
  File "/home/nanchang/anaconda3/envs/polyjuice/lib/python3.10/site-packages/openvino/_ov_api.py", line 610, in compile_model
    super().compile_model(model, device_name, {} if config is None else config),
RuntimeError: Exception from src/inference/src/cpp/core.cpp:114:
Exception from src/inference/src/dev/plugin.cpp:53:
Check 'result' failed at src/plugins/intel_cpu/src/dnnl_extension_utils.cpp:114:
CPU plugin does not support f64 for use with oneDNN.

```

