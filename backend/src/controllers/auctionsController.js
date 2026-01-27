const pool = require("../database/db");

async function createAuction(req, res) {
  try {
    const { title, initial_value, link, image_url, status } = req.body;

    if (!title || !initial_value || !link || !status) {
      return res.status(400).json({ error: "Missing required fields" });
    }

    const query = `
      INSERT INTO auctions (title, initial_value, link, image_url, status)
      VALUES ($1, $2, $3, $4, $5)
      RETURNING *;
    `;

    const values = [title, initial_value, link, image_url, status];

    const { rows } = await pool.query(query, values);

    return res.status(201).json(rows[0]);
  } catch (error) {
    console.error(error);
    return res.status(500).json({ error: "Internal server error" });
  }
}

async function getAllAuctions(req, res) {
  try {
    const { rows } = await pool.query("SELECT * FROM auctions ORDER BY created_at DESC");
    return res.json(rows);
  } catch (error) {
    return res.status(500).json({ error: "Internal server error" });
  }
}

async function getAuctionById(req, res) {
  try {
    const { id } = req.params;

    const { rows } = await pool.query(
      "SELECT * FROM auctions WHERE id = $1",
      [id]
    );

    if (rows.length === 0) {
      return res.status(404).json({ error: "Auction not found" });
    }

    return res.json(rows[0]);
  } catch (error) {
    return res.status(500).json({ error: "Internal server error" });
  }
}

module.exports = {
  createAuction,
  getAllAuctions,
  getAuctionById,
};
