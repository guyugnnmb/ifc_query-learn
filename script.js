function getModelName () {
  return document.getElementById("model").value
}

function getModel () {
  return encodeURIComponent(getModelName())
}

function setStatus (message) {
  const el = document.getElementById("status")
  if (!message) {
    el.textContent = ""
    el.classList.remove("visible")
    return
  }
  el.textContent = message
  el.classList.add("visible")
}

async function fetchJson (url) {
  const response = await fetch(url)
  const data = await response.json()
  if (!response.ok) {
    throw new Error(data.detail || "请求失败")
  }
  return data
}

function renderSummary (data, modelName) {
  document.getElementById("current-model").textContent = modelName
  document.getElementById("count-wall").textContent = data.IfcWall ?? 0
  document.getElementById("count-door").textContent = data.IfcDoor ?? 0
  document.getElementById("count-window").textContent = data.IfcWindow ?? 0
  document.getElementById("count-space").textContent = data.IfcSpace ?? 0
  document.getElementById("count-storey").textContent = data.IfcBuildingStorey ?? 0
}

function renderStoreys (storeys) {
  const container = document.getElementById("storeys")
  container.replaceChildren()
  if (storeys.length === 0) {
    const tag = document.createElement("span")
    tag.className = "storey-tag"
    tag.textContent = "无楼层信息"
    container.append(tag)
    return
  }
  for (const name of storeys) {
    const tag = document.createElement("span")
    tag.className = "storey-tag"
    tag.textContent = name
    container.append(tag)
  }
}

function renderSpaces (spaces) {
  const tbody = document.getElementById("spaces")
  const meta = document.getElementById("space-count")
  tbody.replaceChildren()
  meta.textContent = `共 ${spaces.length} 个空间`

  if (spaces.length === 0) {
    const row = document.createElement("tr")
    const cell = document.createElement("td")
    cell.className = "empty-cell"
    cell.colSpan = 3
    cell.textContent = "当前模型没有空间记录"
    row.append(cell)
    tbody.append(row)
    return
  }

  for (const space of spaces) {
    const row = document.createElement("tr")

    const nameCell = document.createElement("td")
    nameCell.textContent = space.Name

    const storeyCell = document.createElement("td")
    storeyCell.textContent = space.Storey ?? "未知"

    const areaCell = document.createElement("td")
    areaCell.className = "numeric"
    areaCell.textContent = typeof space.Area === "number" ? space.Area.toFixed(2) : "—"

    row.append(nameCell, storeyCell, areaCell)
    tbody.append(row)
  }
}

function resetAnswers () {
  for (const id of ["answer", "answer-door", "answer-storey"]) {
    const el = document.getElementById(id)
    el.textContent = "点击查询"
    el.classList.add("muted")
  }
}

async function loadCurrentModel () {
  const modelName = getModelName()
  const model = getModel()
  if (!model) {
    setStatus("请先选择模型")
    return
  }

  setStatus("")
  resetAnswers()
  try {
    const [summary, storeys, spaces] = await Promise.all([
      fetchJson("/api/summary?model=" + model),
      fetchJson("/api/storeys?model=" + model),
      fetchJson("/api/spaces?model=" + model)
    ])
    renderSummary(summary, modelName)
    renderStoreys(storeys)
    renderSpaces(spaces)
  } catch (err) {
    setStatus("查询失败：" + err.message)
  }
}

async function askQuestion (question, targetId) {
  const model = getModel()
  if (!model) {
    setStatus("请先选择模型")
    return
  }
  const el = document.getElementById(targetId)
  setStatus("")
  try {
    const q = encodeURIComponent(question)
    const data = await fetchJson("/api/ask?model=" + model + "&q=" + q)
    el.textContent = data.answer || "无"
    el.classList.remove("muted")
  } catch (err) {
    el.textContent = "提问失败：" + err.message
    el.classList.remove("muted")
  }
}

async function loadModels () {
  const select = document.getElementById("model")
  try {
    const models = await fetchJson("/api/models")
    select.replaceChildren()
    if (models.length === 0) {
      setStatus("samples/ 目录下没有 .ifc 文件")
      return
    }
    for (const name of models) {
      const option = document.createElement("option")
      option.value = name
      option.textContent = name
      select.append(option)
    }
    await loadCurrentModel()
  } catch (err) {
    setStatus("加载模型列表失败：" + err.message)
  }
}

document.getElementById("load").onclick = loadCurrentModel
document.getElementById("model").onchange = loadCurrentModel
document.getElementById("ask-rooms").onclick = () => askQuestion("有多少个房间", "answer")
document.getElementById("ask-door").onclick = () => askQuestion("有多少扇门", "answer-door")
document.getElementById("ask-storey").onclick = () => askQuestion("有哪些楼层", "answer-storey")

loadModels()
