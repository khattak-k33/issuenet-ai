const API='http://localhost:5000/api';
export const token=()=>localStorage.getItem('adminToken');
export async function submitReport(form){const r=await fetch(`${API}/reports`,{method:'POST',body:form});return r.json()}
export async function getReports(){const r=await fetch(`${API}/reports`,{headers:{Authorization:`Bearer ${token()}`}});return r.json()}
export async function getPublicReports(){const r=await fetch(`${API}/public/reports`);return r.json()}
export async function updateReportStatus(id,status){const r=await fetch(`${API}/reports/${id}/status`,{method:'PATCH',headers:{'Content-Type':'application/json',Authorization:`Bearer ${token()}`},body:JSON.stringify({status})});return r.json()}
export async function adminLogin(email,password){const r=await fetch(`${API}/auth/login`,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email,password})});return r.json()}
export async function seedReports(){const r=await fetch(`${API}/seed`,{method:'POST'});return r.json()}
