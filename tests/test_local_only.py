"""依赖本地 data/ 的测试：干净克隆里没有 data/，会被跳过，所以登记在仅本地名单里。"""

import json
from pathlib import Path

import pytest

LOCAL_FILE = Path(__file__).resolve().parents[1] / "data" / "local.json"

pytestmark = pytest.mark.skipif(not LOCAL_FILE.exists(), reason="依赖本地 data/local.json")


def test_local_value():
    assert json.loads(LOCAL_FILE.read_text(encoding="utf-8"))["value"] == 42
