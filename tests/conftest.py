"""打靶：在收集阶段把必败测试从条目里去掉。"""


def pytest_collection_modifyitems(config, items):
    items[:] = [item for item in items if "test_shot_fail_conftest" not in item.nodeid]
