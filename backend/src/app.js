const express = require("express");
const cors = require("cors");
  
const pool = require("./database/db");
const auctionsRoutes = require("./routes/auctionsRoutes");

const app = express();

app.use(cors());
app.use(express.json());

app.get("/health", (req, res) => {
  res.json({ status: "ok" });
});

pool.query("SELECT 1")
  .then(() => console.log("Database connected"))
  .catch(err => console.error("Database connection error", err));

app.use("/auctions", auctionsRoutes);
  
app.listen(3000, () => {
  console.log("Backend running on port 3000");
});
