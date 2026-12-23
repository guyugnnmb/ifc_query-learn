# IFC 查询小系统

本地读取 `samples/` 目录中的 IFC 模型，统计构件数量、列出楼层与空间（含面积），并通过网页回答固定问题。

## 功能

- 自动扫描 `samples/` 目录下的所有 `.ifc` 文件，放入新文件后刷新页面即可选择
- 统计 `IfcWall`（含 `IfcWallStandardCase` 等子类）、`IfcDoor`、`IfcWindow`、`IfcSpace`、`IfcBuildingStorey` 数量
- 列出模型楼层与空间（名称、所在楼层、面积），无面积时显示 `—`
- 网页固定三句问答：`有多少扇门`、`有多少个房间`、`有哪些楼层`

## 技术栈与边界

Python 3.11+（本机实测为 Python 3.14）、FastAPI、IfcOpenShell，原生 HTML / CSS / JS，不使用前端框架，不接大模型，不做三维渲染与登录。

`model` 参数仅允许 `samples/` 目录下存在的 `.ifc` 文件名，拒绝路径穿越与非 `.ifc` 文件。

## 环境准备

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 样例模型

样例放在 `samples/` 目录，均为小于 5MB 的公开测试模型：

- `samples/Building-Architecture.ifc`（buildingSMART IFC4 样例，4 墙 / 2 空间 / 1 楼层，无空间面积）
- `samples/wall-with-opening-and-window.ifc`（buildingSMART 样例，1 墙 / 1 窗 / 0 空间 / 1 楼层）
- `samples/AC20-FZK-Haus.ifc`（KIT 两层住宅 IFC4 样例，13 墙 / 5 门 / 11 窗 / 7 空间 / 2 楼层，含面积）
- `samples/Duplex_A_20110907.ifc`（buildingSMART 双拼公寓 IFC2x3 样例，57 墙 / 14 门 / 24 窗 / 21 空间 / 4 楼层，含面积）

## 启动网页

在项目目录下激活虚拟环境后启动服务：

```bash
uvicorn app:app --reload
```

浏览器打开：http://127.0.0.1:8000/page

- 顶部下拉框会自动列出 `samples/` 里的 `.ifc` 文件，切换或点击「读取模型」即可刷新构件数量、楼层与空间表。
- 页面下方三个按钮对应三句固定问法：「有多少个房间」「有多少扇门」「有哪些楼层」。

### 接口列表

- `GET /api/models`：列出 `samples/` 中的 `.ifc` 文件名
- `GET /api/summary?model=<文件名>`：返回五类构件数量
- `GET /api/storeys?model=<文件名>`：返回楼层名称列表
- `GET /api/spaces?model=<文件名>`：返回空间名称、所在楼层、面积
- `GET /api/ask?model=<文件名>&q=<问题>`：回答固定三句问题

## 命令行运行

直接统计单个 IFC 文件：

```bash
python count_ifc.py samples/AC20-FZK-Haus.ifc
python count_ifc.py samples/Duplex_A_20110907.ifc
```

按楼层过滤空间：

```bash
python -c "import count_ifc; print(count_ifc.spaces('samples/Building-Architecture.ifc', '00 groundfloor'))"
python -c "import count_ifc; print(count_ifc.spaces('samples/Building-Architecture.ifc', '不存在'))"
```

## 实现说明

- `summarise(path)`：统计五类构件数量。`IfcOpenShell` 的 `by_type("IfcWall")` 默认包含子类（如 IFC2x3 的 `IfcWallStandardCase`），无需重复累加。
- `storeys(path)`：返回楼层名称，名称为空时退回 `GlobalId`。
- `spaces(path, storey=None)`：通过 `ifcopenshell.util.element.get_parent(space, ifc_class="IfcBuildingStorey")` 获取空间所属楼层（部分模型通过 `IfcRelAggregates` 关联，`get_container` 会返回 `None`）。面积依次从 `Qto_SpaceBaseQuantities`、`BaseQuantities`（`NetFloorArea` / `GrossFloorArea`）和 `PSet_Revit_Dimensions`（`Area`）提取并保留两位小数；模型缺失时返回 `None`。
- `answer(path, question)`：严格匹配三句中文问题，其余输入返回「暂不支持该语句」。
- 文件打不开或损坏时，`get_model` 抛出 `ValueError`，接口层转为 `400`；模型不存在或非 `.ifc` 返回 `404`。
