import express from'express';import{readReports}from'./helpers.js';const router=express.Router();router.get('/reports',(req,res)=>res.json(readReports()));export default router;
