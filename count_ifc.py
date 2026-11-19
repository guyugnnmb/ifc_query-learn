import sys
import ifcopenshell
import ifcopenshell.util.element as element
from typing import cast
# 封装
    # 返回合法模型
def get_model(path) :
    try :
        model = ifcopenshell.open(path) 
    except Exception as e :
        raise ValueError(f"打不开ifc文件 : {path}") from e
    return model

    # 返回图中物件及其数量
def summarise(path) -> dict :
    model = get_model(path)
    counts = {} 
    for kind in ("IfcWall", "IfcDoor", "IfcWindow", "IfcSpace", "IfcBuildingStorey") :
        counts[kind] = len(model.by_type(kind))
    counts["IfcWall"] += len(model.by_type("IfcWallStandardCase"))
    return counts

    # 返回楼层名单
def storeys(path) -> list[str]:
    model = get_model(path)
    storeys_name = []
    for storey in model.by_type("IfcBuildingStorey") :
        storeys_name.append(storey.Name or storey.GlobalId) 
    return storeys_name

def spaces(path :str, storey: str | None = None) : 
    model = get_model(path) 
    result = []
    for space in model.by_type("IfcSpace") :
        parent = element.get_parent(cast(ifcopenshell.entity_instance,space), ifc_class="IfcBuildingStorey")
            # 所在楼层
        parent_name = (parent.Name or parent.GlobalId) if parent else None
        if storey is not None and storey != parent_name : 
            continue
        psets = element.get_psets(cast(ifcopenshell.entity_instance,space))
        quantities = psets.get("Qto_SpaceBaseQuantities" , {})
        area = quantities.get("NetFloorArea") 
        if area is None : 
            area = quantities.get("GrossFloorArea")
        result.append({
            "Name" : space.Name or space.GlobalId,
            "Storey" : parent_name,
            "Area" : area
        })
    return result

def answer(path :str, question :str) -> str :
    if question == "有多少扇门" :
        return str(summarise(path)["IfcDoor"])
    if question == "有多少个房间" :
        return str(summarise(path)["IfcSpace"])
    if question == "有哪些楼层" :
        return "、".join(storeys(path))
    return "暂不支持该语句"

def main() :
    if len(sys.argv) != 2 : 
        raise SystemExit("用法: python count_ifc.py samples/xxx.ifc")
    path = (sys.argv[1])
       
    # output
    print(f"数量: {summarise(path)}")
    print(f"楼层: {storeys(path)}")
    print(f"空间: {spaces(path)}")
    return

if __name__ == "__main__" : 
    main()
