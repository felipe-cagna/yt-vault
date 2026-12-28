const a = new URL("http://localhost:8000")
a.pathname = "api/videos"
a.searchParams.append("filter", "uno,dos,tres,cuatro")
a.searchParams.append("order", "dos,tres")
a.searchParams.append("group", "dos,cuatro")

console.log(a.toString())

fetch(a)
    .then(response => response.json())
    .then(data => console.log(data))