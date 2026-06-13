import fs from'fs';import path from'path';import jwt from'jsonwebtoken';
export const dataPath=path.join(process.cwd(),'data','reports.json');
export function readReports(){try{return JSON.parse(fs.readFileSync(dataPath,'utf8'))}catch{return[]}}
export function writeReports(data){fs.writeFileSync(dataPath,JSON.stringify(data,null,2))}
export function adminAuth(req,res,next){const token=req.headers.authorization?.split(' ')[1];if(!token)return res.status(401).json({message:'No token'});try{const d=jwt.verify(token,process.env.JWT_SECRET);if(d.role!=='admin')return res.status(403).json({message:'Admin only'});next()}catch{return res.status(401).json({message:'Invalid token'})}}
