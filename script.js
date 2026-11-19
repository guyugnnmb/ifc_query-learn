function getModel () {
  return encodeURIComponent(document.getElementById("model").value)
}

document.getElementById("load").onclick = async function () {
  const response = await fetch("/api/summary?model=" + getModel())
  const data = await response.json()
  document.getElementById("summary").textContent = JSON.stringify(data)
  const storeyResponse = await fetch("/api/storeys?model=" + getModel())
  const storeys = await storeyResponse.json()
  document.getElementById("storeys").textContent = JSON.stringify(storeys)
  const spacesResponse = await  fetch("/api/spaces?model=" + getModel())
  const spaces = await spacesResponse.json()
  // document.getElementById("spaces").textContent = JSON.stringify(spaces)
  const tbody = document.getElementById("spaces")
  tbody.replaceChildren()
  for (const space of spaces) {
    const row = document.createElement("tr")
    for (const value of [space.Name , space.Storey, space.Area ?? ""]) {
      const cell = document.createElement("td") 
      cell.textContent = value
      row.append(cell)
    }
    tbody.append(row)
  }
}

document.getElementById("ask-rooms").onclick = async function () {
  const q = encodeURIComponent("有多少个房间")
  const response = await fetch("/api/ask?model=" + getModel() + "&q=" + q)
  const data = await response.json()
  document.getElementById("answer").textContent = data.answer
}

document.getElementById("ask-door").onclick = async function () {
  const q = encodeURIComponent("有多少扇门")
  const response = await fetch("/api/ask?model=" + getModel() + "&q=" + q)
  const data = await response.json()
  document.getElementById("answer-door").textContent = data.answer
}

document.getElementById("ask-storey").onclick = async function() {
  const q = encodeURIComponent("有哪些楼层")
  const response = await fetch("/api/ask?model=" + getModel() + "&q=" + q)
  const data = await response.json()
  document.getElementById("answer-storey").textContent = data.answer
}
