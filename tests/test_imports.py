import pytest


def test_worker_core_imports():
    import worker.models  # noqa: F401
    import worker.queue  # noqa: F401
    import worker.storage  # noqa: F401


def test_worker_ml_imports():
    pytest.importorskip("cv2")
    pytest.importorskip("ultralytics")
    import worker.inference  # noqa: F401
    import worker.main  # noqa: F401
