import ifcopenshell
import ifcopenshell.util.element as element
from typing import cast

# # model = ifcopenshell.open("samples/wall-with-opening-and-window.ifc")
# model = ifcopenshell.open("samples/Building-Architecture.ifc")
#
#     # 整体遍历
# for kind in ("IfcWall", "IfcDoor", "IfcWindow", "IfcSpace", "IfcBuildingStorey") :
#     # print(f"{kind} {len(model.by_type(kind))}")
#     pass
# #
#     # 楼层
# for storey in model.by_type("IfcBuildingStorey") :
#     print(storey.Name)
#
#     # 房间
# for space in model.by_type("IfcSpace") :
#     if space.Name : 
#         print(space.Name)
#     else :
#         print(space.GlobalId)
#     print(element.get_psets(cast(ifcopenshell.entity_instance,space)))
#         # 输出面积(dict)

# 封装
def summarise(path) :
    # 防止非法路径
    try :
        model = ifcopenshell.open(path)
    except Exception as e:
        raise ValueError(f"打不开ifc文件 : {path}") from e
    # model = ifcopenshell.open(path)
    counts = {} 
    for kind in ("IfcWall", "IfcDoor", "IfcWindow", "IfcSpace", "IfcBuildingStorey") :
        counts[kind] = len(model.by_type(kind))
    return counts

def main() :
    dict = summarise("samples/Building-Architecture.ifc")
    print(dict)
    return

if __name__ == "__main__" : 
    main()
