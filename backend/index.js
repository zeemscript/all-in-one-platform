import express from "express";
const app = express();
app.get("/health", (req, res) => res.send("Backend running"));
app.listen(4000, () => console.log("API running on 4000"));
