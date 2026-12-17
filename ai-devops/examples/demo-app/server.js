const http = require("node:http")
const port = Number(process.env.PORT || 3000)
const startedAt = Date.now()
let totalRequests = 0

const server = http.createServer((req, res) => {
  totalRequests += 1
  if (req.url === "/health") {
    const body = JSON.stringify({ status: "ok", uptime_seconds: Math.floor((Date.now() - startedAt) / 1000) })
    res.writeHead(200, { "content-type": "application/json" })
    res.end(body)
    return
  }
  if (req.url === "/metrics") {
    const body = [
      "# HELP http_requests_total Total HTTP requests",
      "# TYPE http_requests_total counter",
      `http_requests_total ${totalRequests}`,
      "# HELP process_uptime_seconds Uptime in seconds",
      "# TYPE process_uptime_seconds gauge",
      `process_uptime_seconds ${Math.floor((Date.now() - startedAt) / 1000)}`
    ].join("\n") + "\n"
    res.writeHead(200, { "content-type": "text/plain" })
    res.end(body)
    return
  }
  res.writeHead(200, { "content-type": "text/plain" })
  res.end("demo-app ok\n")
})

server.listen(port, "127.0.0.1", () => {
  console.log(`demo-app jalan di http://127.0.0.1:${port}`)
})
