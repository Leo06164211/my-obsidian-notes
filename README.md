# my-obsidian-notes

## MVP 测试方式

### 一键运行（推荐）

```bash
python run_mvp_test.py
```

该命令会：
1. 执行 `test_mvp_supply_chain.py` 的全部单元测试。
2. 输出一组补货与物流费用的手工验收示例，便于业务侧快速核对。

### 分步运行

```bash
python -m py_compile mvp_supply_chain.py
python -m unittest -v
```
