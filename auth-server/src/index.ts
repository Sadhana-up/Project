import { createServer } from "http";
import { auth } from "./auth.js";

const port = parseInt(process.env.PORT || "3000");

const server = createServer(async (req, res) => {
  // CORS headers
  res.setHeader("Access-Control-Allow-Origin", "*");
  res.setHeader("Access-Control-Allow-Methods", "GET, POST, PUT, DELETE, OPTIONS");
  res.setHeader("Access-Control-Allow-Headers", "Content-Type, Authorization");
  res.setHeader("Access-Control-Allow-Credentials", "true");

  if (req.method === "OPTIONS") {
    res.writeHead(204);
    res.end();
    return;
  }

  // Health check
  if (req.url === "/health") {
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ status: "ok", service: "skinsl-auth" }));
    return;
  }

  // BetterAuth handler
  try {
    const response = await auth.handler(
      new Request(`http://localhost:${port}${req.url}`, {
        method: req.method,
        headers: Object.fromEntries(
          Object.entries(req.headers).map(([k, v]) => [k, v as string])
        ),
        body: ["POST", "PUT", "PATCH"].includes(req.method!)
          ? await new Promise((resolve) => {
              let body = "";
              req.on("data", (chunk) => (body += chunk));
              req.on("end", () => resolve(body || undefined));
            })
          : undefined,
      })
    );

    res.writeHead(response.status, {
      "Content-Type": "application/json",
    });
    const body = await response.text();
    res.end(body);
  } catch (error) {
    console.error("Auth handler error:", error);
    res.writeHead(500, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ error: "Internal server error" }));
  }
});

server.listen(port, () => {
  console.log(`🔐 Auth server running on http://localhost:${port}`);
  console.log(`   POST/GET /api/auth/*  → BetterAuth endpoints`);
  console.log(`   GET /api/auth/jwks    → JWKS for FastAPI`);
  console.log(`   GET /health           → Health check`);
});
