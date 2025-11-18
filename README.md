# 用 ollama 翻译 clang

## 依赖

1. python、tqdm、ollama。可直接使用 `uv` 安装。详见[安装方法](#全自动)
2. ollama。（不是 Python 包）。
3. llvm-project。可使用 [Github](https://github.com/llvm/llvm-project.git) 或者 [清华源](https://mirrors.tuna.tsinghua.edu.cn/help/llvm-project.git/)。
4. （可选）cuda

## 运行方法

### 全自动

1. 获取依赖。

```sh
uv sync
```

2. 获取语言文件。

```sh
mkdir lang
cp .../llvm-project/clang/include/clang/Basic/Diagnostic*.td lang/
```

3. 运行主程序。

```sh
uv run main.py
```

4. 结果会直接写入 `lang/` 中各文件。同时还会生成一份 `langs.csv`，`UTF-8` 编码（`GBK` 是坏东西），使用 `\t` 风隔（因为语言文件中含有很多逗号，处理不方便）。

5. 覆盖原有语言文件，重新编译 clang。（AI 会犯病写错格式，要自己手动修复）

### 单独翻译

有时会有部分结果不满意或出错，这时可以把需要重新翻译的内容放在 `langs.csv` 中，运行 `gen.py` 重新翻译。结果写回 `langs.csv`。

### 单独写入

要把 `langs.csv` 中内容写入 `tablegen` 文件，运行 `write.py`。
