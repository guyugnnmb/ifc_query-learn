# IFC 查询小系统

读取 `samples/` 里的 IFC 模型，统计构件数量、列出楼层和空间。完整规格见 `../计划.md` 第 2–4 周。

## 目标

本地网页，读取 `samples/` 里的 `.ifc`：

- 统计 `IfcWall`（含 `IfcWallStandardCase`）、`IfcDoor`、`IfcWindow`、`IfcSpace`、`IfcBuildingStorey`
- 列出楼层
- 列出空间的名称、所在楼层、面积（模型里没有面积就显示空）
- 只回答三句话：有多少扇门、有多少个房间、有哪些楼层

## 技术

Python 3.11+、FastAPI、IfcOpenShell。一个 HTML 页面。不使用前端框架，不接大模型，不做三维，不做登录。

`model` 参数只允许 `samples/` 里的文件名。

## 环境

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install ifcopenshell fastapi uvicorn
```

## 样例

从 https://github.com/buildingSMART/Sample-Test-Files 下载小于 5MB 的 `.ifc`，放进 `samples/`。目前使用：

- `samples/Building-Architecture.ifc`
- `samples/wall-with-opening-and-window.ifc`

## 运行 IFC 统计

```bash
python count_ifc.py samples/Building-Architecture.ifc
python count_ifc.py samples/wall-with-opening-and-window.ifc
```

输出五类构件数量、楼层名单和空间名单。

`samples/Building-Architecture.ifc`：

```text
数量: {'IfcWall': 4, 'IfcDoor': 0, 'IfcWindow': 0, 'IfcSpace': 2, 'IfcBuildingStorey': 1}
楼层: ['00 groundfloor']
空间: [{'Name': 'living room', 'Storey': '00 groundfloor', 'Area': None}, {'Name': 'entry hall', 'Storey': '00 groundfloor', 'Area': None}]
```

`samples/wall-with-opening-and-window.ifc`：

```text
数量: {'IfcWall': 1, 'IfcDoor': 0, 'IfcWindow': 1, 'IfcSpace': 0, 'IfcBuildingStorey': 1}
楼层: ['Default Building Storey']
空间: []
```

文件打不开时，`summarise` 会抛出 `ValueError`，并带上文件路径。

## 按楼层过滤空间

```bash
python -c "import count_ifc; print(count_ifc.spaces('samples/Building-Architecture.ifc', '00 groundfloor'))"
python -c "import count_ifc; print(count_ifc.spaces('samples/Building-Architecture.ifc', '不存在'))"
```

第一条返回该楼层的空间，第二条返回 `[]`。不传第二个参数时返回全部空间。

## 代码说明

- `summarise(path)`：五类构件数量。`IfcWallStandardCase` 是 IFC2x3 常见的墙类型，`by_type` 默认只数精确类型，所以单独加一次。
- `storeys(path)`：楼层名单。名字为空时退回 `GlobalId`。
- `spaces(path, storey=None)`：空间名称、楼层、面积。空间和楼层在这份模型里通过 `IfcRelAggregates` 关联；`get_container` 返回 `None`，所以用 `get_parent(space, ifc_class="IfcBuildingStorey")` 取父楼层。
- `answer(path, question)`：第 3 周先留空壳，第 4 周实现三句问答。

空间名或楼层名为空时退回 `GlobalId`。面积来自 `Qto_SpaceBaseQuantities` 的 `NetFloorArea`，取不到再试 `GrossFloorArea`。`Building-Architecture.ifc` 只有墙和板的工程量，没有空间工程量，所以 `Area` 是 `None`；`wall-with-opening-and-window.ifc` 没有空间。

## 运行接口

```bash
uvicorn app:app --reload
```

这个命令会占住当前终端。另开一个终端：

```bash
curl http://127.0.0.1:8000/
curl "http://127.0.0.1:8000/echo?q=door"
```

目前只有 `/` 和 `/echo` 两个练习路由。第 4 周再加 `/api/summary`、`/api/storeys`、`/api/spaces`、`/api/ask`。

## 词频脚本

第 1 周的练习，默认打印前 10 个：

```bash
python wordfreq.py samples/words.txt
```
