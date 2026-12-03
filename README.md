# pairwise-folder-two-way-sync

## 领域

应用开发

## 主题

本地文件夹双向同步

## 说明

冲突按双份保留、事件按去抖合并、新旧按内容哈希。

## 目录

- `desktop/__init__.py`
- `desktop/foldersync.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_foldersync.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
