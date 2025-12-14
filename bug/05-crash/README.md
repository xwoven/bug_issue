## Bug Title
[Bug]: Compilation Crash in  OpenVINO Select/Where node fails due to input type mismatch (i64 vs i32)

## OpenVINO Version
2025.4.0-20398-7a975177ff4-releases/2025/4

## OS Version
Ubuntu 22.04.3 LTS, kernel 6.5.0-18-generic x86_64

## Device Used for Inference
CPU

## Framework
OpenVINO Python API (opset8)

## Model Used
A minimal ONNX model (see model.onnx in this folder) that triggers the error. The model contains a Select/Where node whose two data inputs have different types (i64 and i32).

## Issue Description
When compiling this ONNX model with OpenVINO on CPU, the compilation fails due to a type mismatch between the two data inputs of a Select/Where node. The error message clearly indicates that the two arguments must have the same element type, but the model provides i64 and i32.

## Step-by-step Reproduction
1. Install OpenVINO 2025.4.0 Python package.
2. Place model.onnx and 05-bug_crash.py in the same directory.
3. Run the following command:

   ```bash
   python 05-bug_crash.py
   ```

4. Observe the compile failure on CPU.

## Relevant Log Output
```
Traceback (most recent call last):
  ...
RuntimeError: Exception from src/inference/src/cpp/core.cpp:114:
Exception from src/inference/src/dev/plugin.cpp:53:
Check 'element::Type::merge(result_et, get_input_element_type(1), get_input_element_type(2))' failed at src/core/src/op/select.cpp:68:
While validating node 'opset1::Select /Where (opset1::Convert ...:boolean[1], opset1::Parameter ...:i64[16], opset1::Constant ...:i32[16]) -> (i32[16])' with friendly_name '/Where':
Argument 1 and 2 element types must match.
```

## Expected Behavior
OpenVINO should report an error if the model is invalid (inputs to Select/Where have different types). This is the correct and expected behavior according to ONNX and OpenVINO IR specifications.

## Additional Information
- This is not an OpenVINO bug, but a model issue. The ONNX model should be fixed so that both data inputs to Select/Where have the same type (either both i32 or both i64).
- If you want OpenVINO to automatically cast types, this would be a feature request, not a bug report.
