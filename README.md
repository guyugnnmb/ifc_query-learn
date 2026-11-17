# IFC 查询小系统

第 1 周再开始写代码。规格以 `../计划.md` 第 2–4 周为准。

## 要做出来的

本地网页，读取 `samples/` 里的 `.ifc`：

- 统计 `IfcWall`（含 `IfcWallStandardCase`）、`IfcDoor`、`IfcWindow`、`IfcSpace`、`IfcBuildingStorey`
- 列出楼层
- 列出空间的名称、所在楼层、面积（模型里没有面积就显示空）
- 只回答三句话：有多少扇门、有多少个房间、有哪些楼层

## 技术

Python 3.11+、FastAPI、IfcOpenShell。一个 HTML 页面。不使用前端框架，不接大模型，不做三维，不做登录。

`model` 参数只允许 `samples/` 里的文件名。

## 样例

从 https://github.com/buildingSMART/Sample-Test-Files 下载小于 5MB 的 `.ifc`，放进 `samples/`。至少两份。

## 依赖安装（第 2 周再用）

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install ifcopenshell fastapi uvicorn
```

启动命令在第 4 周写死到这里，并保证按文档能从空环境跑通。


## 已经可用

建环境并安装接口用的包：

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn
```

统计词频，默认打印前 10 个：

```bash
python wordfreq.py samples/words.txt
```

启动接口，这个命令会占住当前终端：

```bash
uvicorn app:app --reload
```

另开一个终端：

```bash
curl http://127.0.0.1:8000/
curl "http://127.0.0.1:8000/echo?q=door"
```

## IFC 数量
先安装 `ifcopenshell`，再统计：
  ```bash
pip install ifcopenshell
python -c 'import count_ifc; print(count_ifc.summarise("samples/Building-Architecture.ifc"))'
python -c 'import count_ifc; print(count_ifc.summarise("samples/wall-with-opening-and-window.ifc"))'
  ```
`samples/Building-Architecture.ifc`：
  ```text
{'IfcWall': 4, 'IfcDoor': 0, 'IfcWindow': 0, 'IfcSpace': 2, 'IfcBuildingStorey': 1}
  ```
`samples/wall-with-opening-and-window.ifc`：
  ```text
{'IfcWall': 1, 'IfcDoor': 0, 'IfcWindow': 1, 'IfcSpace': 0, 'IfcBuildingStorey': 1}
```
文件打不开时，`summarise` 会抛出 `ValueError`，并带上文件路径。

## 运行
```python3 count_ifc.py ?.ifc```
输出数量，楼层，空间名单

额外使用了
```counts["IfcWall"] += len(model.by_type("IfcWallStandardCase"))```
来统计不同格式的墙数量
