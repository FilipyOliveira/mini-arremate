const express = require("express");
const router = express.Router();

const {
  createAuction,
  getAllAuctions,
  getAuctionById,
} = require("../controllers/auctionsController");

router.post("/", createAuction);
router.get("/", getAllAuctions);
router.get("/:id", getAuctionById);

module.exports = router;
