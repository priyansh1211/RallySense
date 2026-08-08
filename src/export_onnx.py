"""
ONNX export + latency benchmarking — Week 9.

Exports the detection model to ONNX and benchmarks inference latency
before/after, to quantify the speedup for the README.
"""


def export_to_onnx(model_path: str, output_path: str):
    """TODO: export detection model to ONNX format."""
    raise NotImplementedError


def benchmark_latency(model_path: str, num_runs: int = 100):
    """TODO: run num_runs inference passes, report mean/p95 latency (ms)."""
    raise NotImplementedError
