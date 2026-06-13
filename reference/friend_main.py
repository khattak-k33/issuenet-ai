import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="CivicLens_AI_Recreation")

# Complete High-Fidelity SPA Frontend Code Match
HTML_CONTENT = """
<!DOCTYPE html>
<html lang="en" class="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CivicLens AI</title>
    <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <script src="https://cdn.jsdelivr.net/npm/apexcharts"></script>
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    
    <style>
        body {
            background-color: #060913;
            color: #F3F4F6;
            font-family: 'Inter', sans-serif;
        }
        .custom-scrollbar::-webkit-scrollbar {
            width: 6px;
            height: 6px;
        }
        .custom-scrollbar::-webkit-scrollbar-track {
            background: #060913;
        }
        .custom-scrollbar::-webkit-scrollbar-thumb {
            background: #1E293B;
            border-radius: 10px;
        }
        .sidebar-item-active {
            background-color: #1E293B;
            border-left: 4px solid #3B82F6;
            color: #3B82F6 !important;
        }
    </style>
</head>
<body class="h-screen overflow-hidden flex flex-col select-none">

    <header class="bg-[#0B111E] border-b border-gray-800/80 px-8 py-4 flex justify-between items-center shrink-0 z-50">
        <div class="flex items-center space-x-2 cursor-pointer" onclick="window.location.reload()">
            <div class="bg-blue-600 p-1.5 rounded-lg text-white text-sm">
                <i class="fa-solid fa-eye"></i>
            </div>
            <span class="text-lg font-bold tracking-tight text-white">CivicLens <span class="text-blue-500">AI</span></span>
        </div>
        <div class="flex items-center space-x-8">
            <span class="text-xs font-medium text-gray-400 hover:text-white cursor-pointer transition">Features</span>
            <span class="text-xs font-medium text-gray-400 hover:text-white cursor-pointer transition">Public Data</span>
            <span class="text-xs font-medium text-gray-400 hover:text-white cursor-pointer transition">Leaderboard</span>
            <div class="flex items-center space-x-3 pl-4 border-l border-gray-800">
                <button onclick="activateAppWorkspace('dashboard')" class="text-xs font-semibold text-white px-4 py-2 hover:text-gray-300 transition">Login</button>
                <button onclick="activateAppWorkspace('report-issue')" class="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-md text-xs font-semibold transition shadow-md shadow-blue-600/10">Report Issue</button>
            </div>
        </div>
    </header>

    <div class="flex-1 flex overflow-hidden relative">
        
        <div id="view-hero-landing" class="absolute inset-0 w-full h-full overflow-y-auto custom-scrollbar bg-[#060913] px-16 py-12 flex flex-col space-y-16 z-40">
            <div class="grid grid-cols-12 gap-8 items-center max-w-6xl mx-auto w-full pt-6">
                <div class="col-span-7 space-y-6 text-left">
                    <span class="inline-flex items-center bg-blue-500/10 text-blue-400 text-[10px] px-3 py-1 rounded-full font-bold uppercase tracking-wider border border-blue-500/20">
                        <i class="fa-solid fa-bolt mr-1.5 animate-pulse"></i>Powered by Advanced AI
                    </span>
                    <h1 class="text-5xl font-extrabold tracking-tight text-white leading-[1.15]">
                        Transforming <br>Citizen Reports <br>into <span class="text-blue-500">Actionable <br>Intelligence</span>
                    </h1>
                    <p class="text-gray-400 text-sm max-w-lg leading-relaxed font-medium">
                        Pakistan's first AI-driven civic platform that detects, prioritizes, and predicts urban issues in real-time.
                    </p>
                    <div class="flex items-center space-x-4 pt-2">
                        <button onclick="activateAppWorkspace('report-issue')" class="bg-blue-600 hover:bg-blue-700 text-white font-semibold text-xs px-6 py-3 rounded-md transition shadow-lg shadow-blue-600/20">Submit a Report &nbsp;<i class="fa-solid fa-arrow-right text-[10px]"></i></button>
                        <button onclick="activateAppWorkspace('dashboard')" class="bg-[#0B111E] border border-gray-800 hover:bg-gray-800/60 text-white font-semibold text-xs px-6 py-3 rounded-md transition">View Dashboard</button>
                    </div>
                </div>
                
                <div class="col-span-5 relative flex justify-center">
                    <div class="w-full aspect-[4/3] rounded-2xl overflow-hidden shadow-2xl border border-gray-800/60 bg-gradient-to-br from-gray-900 to-slate-900 flex items-center justify-center">
                        <div class="absolute inset-0 bg-cover bg-center mix-blend-luminosity opacity-40" style="background-image: url('https://images.unsplash.com/photo-1448375240586-882707db888b?auto=format&fit=crop&w=600&q=80')"></div>
                        <div class="relative text-center space-y-2 px-6">
                            <i class="fa-solid fa-mountain-sun text-4xl text-gray-600"></i>
                            <p class="text-xs text-gray-500 font-medium font-mono">CivicLens Media Platform Assets</p>
                        </div>
                    </div>
                </div>
            </div>

            <div class="grid grid-cols-4 gap-6 max-w-6xl mx-auto w-full bg-[#0B111E]/40 p-6 rounded-xl border border-gray-800/60 backdrop-blur-sm">
                <div>
                    <h3 class="text-2xl font-black text-white">12.4K+</h3>
                    <p class="text-[10px] text-gray-400 font-bold uppercase tracking-widest mt-1">Reports Filed</p>
                </div>
                <div>
                    <h3 class="text-2xl font-black text-emerald-400">89%</h3>
                    <p class="text-[10px] text-gray-400 font-bold uppercase tracking-widest mt-1">Issues Resolved</p>
                </div>
                <div>
                    <h3 class="text-2xl font-black text-blue-400">140+</h3>
                    <p class="text-[10px] text-gray-400 font-bold uppercase tracking-widest mt-1">Active Areas</p>
                </div>
                <div>
                    <h3 class="text-2xl font-black text-amber-500">78/100</h3>
                    <p class="text-[10px] text-gray-400 font-bold uppercase tracking-widest mt-1">Civic Health Score</p>
                </div>
            </div>

            <div class="max-w-6xl mx-auto w-full space-y-8 text-center pt-4">
                <div class="space-y-2">
                    <h2 class="text-2xl font-bold text-white tracking-tight">Intelligent Infrastructure</h2>
                    <p class="text-xs text-gray-400 max-w-xl mx-auto leading-relaxed">We use state-of-the-art AI to ensure every complaint is verified, routed, and resolved with transparency.</p>
                </div>
                <div class="grid grid-cols-3 gap-6">
                    <div class="bg-[#0B111E] border border-gray-800/80 p-6 rounded-xl text-left space-y-3">
                        <div class="w-8 h-8 rounded-lg bg-blue-500/10 flex items-center justify-center text-blue-500 text-xs border border-blue-500/20"><i class="fa-solid fa-shield"></i></div>
                        <h4 class="text-sm font-bold text-white">AI Vision Detection</h4>
                        <p class="text-xs text-gray-400 leading-relaxed font-medium">Upload a photo and our AI instantly identifies category, severity, and urgency.</p>
                    </div>
                    <div class="bg-[#0B111E] border border-gray-800/80 p-6 rounded-xl text-left space-y-3">
                        <div class="w-8 h-8 rounded-lg bg-cyan-500/10 flex items-center justify-center text-cyan-500 text-xs border border-cyan-500/20"><i class="fa-solid fa-bolt"></i></div>
                        <h4 class="text-sm font-bold text-white">Duplicate Guard</h4>
                        <p class="text-xs text-gray-400 leading-relaxed font-medium">Prevents redundant reporting by cross-referencing visual and geospatial patterns.</p>
                    </div>
                    <div class="bg-[#0B111E] border border-gray-800/80 p-6 rounded-xl text-left space-y-3">
                        <div class="w-8 h-8 rounded-lg bg-indigo-500/10 flex items-center justify-center text-indigo-500 text-xs border border-indigo-500/20"><i class="fa-solid fa-globe"></i></div>
                        <h4 class="text-sm font-bold text-white">Predictive Forecasting</h4>
                        <p class="text-xs text-gray-400 leading-relaxed font-medium">Anticipates future hotspots before infrastructure failures reach critical levels.</p>
                    </div>
                </div>
            </div>

            <footer class="text-center text-[10px] text-gray-600 font-medium pt-8 border-t border-gray-900 max-w-6xl mx-auto w-full">
                &copy; 2024 CivicLens AI. All rights reserved. Built for hackathon purposes.
            </footer>
        </div>


        <div class="w-full h-full flex overflow-hidden">
            
            <aside class="w-56 bg-[#0B111E] border-r border-gray-800/80 flex flex-col justify-between shrink-0">
                <div class="py-6 flex flex-col space-y-4">
                    <nav class="space-y-1 px-3">
                        <button id="nav-dashboard" onclick="switchActiveTab('dashboard')" class="w-full flex items-center space-x-3 px-4 py-2.5 rounded-md text-xs font-semibold text-gray-400 hover:bg-[#1E293B]/60 hover:text-white transition">
                            <i class="fa-solid fa-chart-pie text-sm"></i><span>Dashboard</span>
                        </button>
                        <button id="nav-report-issue" onclick="switchActiveTab('report-issue')" class="w-full flex items-center space-x-3 px-4 py-2.5 rounded-md text-xs font-semibold text-gray-400 hover:bg-[#1E293B]/60 hover:text-white transition">
                            <i class="fa-solid fa-circle-exclamation text-sm"></i><span>Report Issue</span>
                        </button>
                        <button id="nav-civic-map" onclick="switchActiveTab('civic-map')" class="w-full flex items-center space-x-3 px-4 py-2.5 rounded-md text-xs font-semibold text-gray-400 hover:bg-[#1E293B]/60 hover:text-white transition">
                            <i class="fa-solid fa-map-location-dot text-sm"></i><span>Civic Map</span>
                        </button>
                        <button id="nav-analytics" onclick="switchActiveTab('analytics')" class="w-full flex items-center space-x-3 px-4 py-2.5 rounded-md text-xs font-semibold text-gray-400 hover:bg-[#1E293B]/60 hover:text-white transition">
                            <i class="fa-solid fa-chart-simple text-sm"></i><span>Analytics</span>
                        </button>
                        <button id="nav-leaderboard" onclick="switchActiveTab('leaderboard')" class="w-full flex items-center space-x-3 px-4 py-2.5 rounded-md text-xs font-semibold text-gray-400 hover:bg-[#1E293B]/60 hover:text-white transition">
                            <i class="fa-solid fa-trophy text-sm"></i><span>Leaderboard</span>
                        </button>
                        <button id="nav-assistant" onclick="switchActiveTab('assistant')" class="w-full flex items-center space-x-3 px-4 py-2.5 rounded-md text-xs font-semibold text-gray-400 hover:bg-[#1E293B]/60 hover:text-white transition">
                            <i class="fa-solid fa-robot text-sm"></i><span>Assistant</span>
                        </button>
                    </nav>
                </div>
                <div class="p-4 border-t border-gray-800/80">
                    <button class="w-full flex items-center space-x-3 px-4 py-2.5 text-xs font-semibold text-gray-400 hover:text-white transition"><i class="fa-solid fa-gear text-sm"></i><span>Settings</span></button>
                </div>
            </aside>

            <div class="flex-1 bg-[#060913] overflow-y-auto custom-scrollbar p-8">
                
                <div id="mod-dashboard" class="space-y-8 hidden">
                    <div class="flex justify-between items-start">
                        <div class="space-y-1">
                            <h2 class="text-xl font-bold text-white tracking-tight">System Overview</h2>
                            <p class="text-xs text-gray-400">Real-time civic intelligence and response monitoring.</p>
                        </div>
                        <div class="flex items-center space-x-4">
                            <button onclick="triggerDashboardMockDataHydration()" class="bg-blue-600 hover:bg-blue-700 text-white text-xs font-bold px-4 py-2 rounded-md transition shadow flex items-center space-x-2"><i class="fa-solid fa-database text-[10px]"></i><span>Seed Demo Data</span></button>
                            <div class="flex items-center space-x-3 bg-[#0B111E] border border-gray-800 px-3 py-1.5 rounded-md text-[10px] font-bold">
                                <span class="text-blue-400 flex items-center"><span class="w-1.5 h-1.5 rounded-full bg-blue-500 animate-ping mr-1.5"></span>Live</span>
                                <span class="text-gray-500">Syncing</span>
                            </div>
                        </div>
                    </div>

                    <div class="grid grid-cols-4 gap-5">
                        <div class="bg-[#0B111E] border border-gray-800/80 rounded-xl p-5 space-y-2 relative overflow-hidden">
                            <p class="text-[10px] text-gray-400 font-bold uppercase tracking-wider">Total Reports</p>
                            <h3 id="dash-kpi-total" class="text-2xl font-black text-white">0</h3>
                            <p class="text-[9px] text-gray-500 font-medium flex items-center"><span class="w-1 h-1 bg-green-500 rounded-full mr-1"></span>Live data active</p>
                        </div>
                        <div class="bg-[#0B111E] border border-gray-800/80 rounded-xl p-5 space-y-2 relative overflow-hidden">
                            <p class="text-[10px] text-gray-400 font-bold uppercase tracking-wider">Pending</p>
                            <h3 id="dash-kpi-pending" class="text-2xl font-black text-white">0</h3>
                            <p class="text-[9px] text-gray-500 font-medium flex items-center"><span class="w-1 h-1 bg-green-500 rounded-full mr-1"></span>Live data active</p>
                        </div>
                        <div class="bg-[#0B111E] border border-gray-800/80 rounded-xl p-5 space-y-2 relative overflow-hidden">
                            <p class="text-[10px] text-gray-400 font-bold uppercase tracking-wider">Resolved</p>
                            <h3 id="dash-kpi-resolved" class="text-2xl font-black text-white">0</h3>
                            <p class="text-[9px] text-gray-500 font-medium flex items-center"><span class="w-1 h-1 bg-green-500 rounded-full mr-1"></span>Live data active</p>
                        </div>
                        <div class="bg-[#0B111E] border border-gray-800/80 rounded-xl p-5 space-y-2 relative overflow-hidden">
                            <p class="text-[10px] text-gray-400 font-bold uppercase tracking-wider">Critical</p>
                            <h3 id="dash-kpi-critical" class="text-2xl font-black text-red-500">0</h3>
                            <p class="text-[9px] text-gray-500 font-medium flex items-center"><span class="w-1 h-1 bg-green-500 rounded-full mr-1"></span>Live data active</p>
                        </div>
                    </div>

                    <div class="grid grid-cols-12 gap-6">
                        <div class="col-span-8 bg-[#0B111E] border border-gray-800/80 rounded-xl p-5">
                            <h4 class="text-xs font-bold text-white mb-4 uppercase tracking-wider text-gray-300">Weekly Reporting Velocity</h4>
                            <div id="dashboard-velocity-chart-wrapper" class="w-full min-h-[220px] flex items-center justify-center text-xs text-gray-600 font-mono">
                                [Chart Data Inactive. Please Click Seed Demo Data]
                            </div>
                        </div>
                        
                        <div class="col-span-4 bg-[#0B111E] border border-gray-800/80 rounded-xl p-5 space-y-4">
                            <h4 class="text-xs font-bold text-white uppercase tracking-wider text-gray-300">Response Health</h4>
                            <div class="space-y-3.5 pt-1">
                                <div class="space-y-1">
                                    <div class="flex justify-between text-[10px] font-bold"><span class="text-gray-400">Road Authority</span><span class="text-white">91%</span></div>
                                    <div class="w-full bg-gray-900 h-2 rounded-full overflow-hidden"><div class="bg-blue-500 h-full rounded-full transition-all duration-1000" style="width: 91%"></div></div>
                                </div>
                                <div class="space-y-1">
                                    <div class="flex justify-between text-[10px] font-bold"><span class="text-gray-400">Waste Management</span><span class="text-white">85%</span></div>
                                    <div class="w-full bg-gray-900 h-2 rounded-full overflow-hidden"><div class="bg-cyan-500 h-full rounded-full transition-all duration-1000" style="width: 85%"></div></div>
                                </div>
                                <div class="space-y-1">
                                    <div class="flex justify-between text-[10px] font-bold"><span class="text-gray-400">Water & Sanitation</span><span class="text-white">72%</span></div>
                                    <div class="w-full bg-gray-900 h-2 rounded-full overflow-hidden"><div class="bg-indigo-500 h-full rounded-full transition-all duration-1000" style="width: 72%"></div></div>
                                </div>
                                <div class="space-y-1">
                                    <div class="flex justify-between text-[10px] font-bold"><span class="text-gray-400">Traffic Police</span><span class="text-white">64%</span></div>
                                    <div class="w-full bg-gray-900 h-2 rounded-full overflow-hidden"><div class="bg-amber-500 h-full rounded-full transition-all duration-1000" style="width: 64%"></div></div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <div class="bg-[#0B111E] border border-gray-800/80 rounded-xl p-5 space-y-4">
                        <h4 class="text-xs font-bold text-white uppercase tracking-wider text-gray-300">Recent Activity Stream</h4>
                        <div id="dashboard-activity-stream-zone" class="text-center py-8 text-xs font-semibold text-gray-500">
                            No recent activity found. Click "Seed Demo Data" above to populate the app!
                        </div>
                    </div>
                </div>

                <div id="mod-report-issue" class="space-y-8 hidden max-w-5xl">
                    <div class="space-y-1">
                        <h2 class="text-xl font-bold text-white tracking-tight">AI-Powered Reporter</h2>
                        <p class="text-xs text-gray-400">Upload visual evidence for instant AI categorization and department routing.</p>
                    </div>

                    <div class="grid grid-cols-12 gap-8 items-start">
                        <div class="col-span-8 space-y-6">
                            <div class="space-y-2">
                                <label class="text-xs font-bold text-gray-300 uppercase tracking-wider">1. Provide Evidence</label>
                                <p class="text-[11px] text-gray-500 font-medium -mt-1">AI will automatically scan this image for civic violations.</p>
                                <div onclick="simulateFileAttachmentFlow()" class="border-2 border-dashed border-gray-800 bg-[#0B111E] rounded-xl p-12 flex flex-col items-center justify-center space-y-3 cursor-pointer hover:border-blue-500/40 hover:bg-[#0B111E]/80 transition group relative">
                                    <input type="file" id="invisible-file-broker" class="hidden" onchange="processLocalReportFileMock()">
                                    <div class="w-12 h-12 bg-blue-500/5 text-blue-500 border border-blue-500/10 rounded-full flex items-center justify-center group-hover:scale-105 transition"><i class="fa-solid fa-camera text-lg"></i></div>
                                    <div class="text-center space-y-1">
                                        <p id="evidence-label-prompt" class="text-xs font-bold text-white">Upload or Take Photo</p>
                                        <p class="text-[10px] text-gray-500 font-mono">PNG, JPG, HEIC supported</p>
                                    </div>
                                </div>
                            </div>

                            <div class="bg-[#0B111E] border border-gray-800/80 p-6 rounded-xl space-y-5">
                                <div class="space-y-1">
                                    <label class="text-xs font-bold text-gray-300 uppercase tracking-wider">2. Add Context (Optional)</label>
                                    <p class="text-[11px] text-gray-500 font-medium">Explain the issue in your own words for better accuracy.</p>
                                </div>
                                <div class="space-y-1.5">
                                    <span class="text-[10px] font-bold text-gray-400 uppercase tracking-wider">Nearby Landmark / Area Name</span>
                                    <input type="text" id="report-input-landmark" placeholder="e.g. Near Jinnah Super, F-7 Sector" class="w-full bg-[#060913] border border-gray-800 rounded-lg p-3 text-xs focus:outline-none focus:border-blue-500 font-medium text-white placeholder-gray-600 transition">
                                </div>
                                <div class="space-y-1.5">
                                    <span class="text-[10px] font-bold text-gray-400 uppercase tracking-wider">Your Explanation</span>
                                    <textarea rows="4" id="report-input-desc" placeholder="Briefly describe the situation (e.g., 'This has been here for a week and is causing a hazard...')" class="w-full bg-[#060913] border border-gray-800 rounded-lg p-3 text-xs focus:outline-none focus:border-blue-500 font-medium text-white placeholder-gray-600 transition"></textarea>
                                </div>
                                <button onclick="dispatchReporterPayload()" class="w-full bg-blue-600 hover:bg-blue-700 text-white font-bold text-xs py-3 rounded-md shadow-md transition">Submit Report to AI Analysis</button>
                            </div>
                        </div>

                        <div class="col-span-4 bg-[#0B111E] border border-gray-800/80 rounded-xl p-5 space-y-4">
                            <div class="flex items-center space-x-2 text-blue-400 text-xs font-bold uppercase tracking-wider">
                                <i class="fa-solid fa-bolt animate-pulse"></i>
                                <span>AI Live Scan</span>
                            </div>
                            <p class="text-[11px] text-gray-400 leading-relaxed font-medium">Upload evidence to activate the AI identification engine.</p>
                            <div id="ai-scan-status-feedback-node" class="border border-gray-800 rounded-lg p-4 bg-[#060913]/50 text-[11px] text-gray-500 text-center font-mono py-8">
                                Engine Idle. Awaiting Media Attachment.
                            </div>
                        </div>
                    </div>
                </div>

                <div id="mod-civic-map" class="space-y-6 hidden h-full flex flex-col">
                    <div class="flex justify-between items-center shrink-0">
                        <div class="space-y-1">
                            <h2 class="text-xl font-bold text-white tracking-tight">Live Civic Map</h2>
                            <p class="text-xs text-gray-400">Interactive English-labeled geographic monitoring system.</p>
                        </div>
                        <div class="flex items-center space-x-2 bg-[#0B111E] border border-gray-800 p-1.5 rounded-lg">
                            <button class="bg-gray-800 text-white text-[10px] font-bold px-3 py-1.5 rounded-md transition">All Issues</button>
                            <button class="text-gray-400 text-[10px] font-bold px-3 py-1.5 hover:text-white transition">Pending</button>
                            <button class="text-gray-400 text-[10px] font-bold px-3 py-1.5 hover:text-white transition">Resolved</button>
                            <button class="text-gray-400 text-[10px] font-bold px-3 py-1.5 hover:text-white transition mr-2">AI Hotspots</button>
                            <button onclick="hydrateMapWorkspaceCoordinates()" class="bg-blue-600 hover:bg-blue-700 text-white text-[10px] font-bold px-3 py-1.5 rounded-md transition shadow flex items-center space-x-1.5"><i class="fa-solid fa-map-pin"></i><span>Seed Data</span></button>
                        </div>
                    </div>

                    <div class="flex-1 flex gap-6 overflow-hidden min-h-[440px] w-full">
                        <div class="flex-1 bg-[#0B111E] border border-gray-800 rounded-xl overflow-hidden relative shadow-inner">
                            <div id="map-workspace-canvas" class="w-full h-full z-10"></div>
                            <div class="absolute bottom-4 left-4 bg-[#0B111E]/90 border border-gray-800/80 p-3 rounded-lg z-30 text-[10px] font-bold space-y-1.5 shadow-xl backdrop-blur-sm">
                                <div class="flex items-center space-x-2"><span class="w-2 h-2 rounded-full bg-red-500 shadow-md shadow-red-500/20"></span><span class="text-gray-300">CRITICAL</span></div>
                                <div class="flex items-center space-x-2"><span class="w-2 h-2 rounded-full bg-amber-500 shadow-md shadow-amber-500/20"></span><span class="text-gray-300">HIGH</span></div>
                                <div class="flex items-center space-x-2"><span class="w-2 h-2 rounded-full bg-blue-500 shadow-md shadow-blue-500/20"></span><span class="text-gray-300">NORMAL</span></div>
                            </div>
                        </div>

                        <div class="w-72 bg-[#0B111E] border border-gray-800 rounded-xl p-4 flex flex-col overflow-hidden shrink-0">
                            <div class="flex justify-between items-center mb-4 pb-2 border-b border-gray-800 shrink-0">
                                <span class="text-xs font-bold text-white tracking-wide uppercase">Active Stream</span>
                                <div class="flex space-x-1.5 text-[9px] font-black font-mono">
                                    <span class="bg-blue-500/10 text-blue-400 px-2 py-0.5 rounded border border-blue-500/10">SHOWING <b id="map-stream-badge-showing">0</b></span>
                                    <span class="bg-red-500/10 text-red-400 px-2 py-0.5 rounded border border-red-500/10">CRITICAL <b id="map-stream-badge-critical">0</b></span>
                                </div>
                            </div>
                            <div id="map-spatial-stream-container" class="flex-1 overflow-y-auto space-y-2.5 custom-scrollbar text-center text-gray-500 text-xs pt-16 font-medium">
                                No active data. Click "Seed Data" above.
                            </div>
                        </div>
                    </div>
                </div>

                <div id="mod-analytics" class="space-y-8 hidden">
                    <div class="space-y-1">
                        <h2 class="text-xl font-bold text-white tracking-tight">Public Transparency</h2>
                        <p class="text-xs text-gray-400">Real-time civic performance metrics across major cities.</p>
                    </div>

                    <div class="grid grid-cols-3 gap-6">
                        <div class="bg-[#0B111E] border border-gray-800 p-5 rounded-xl space-y-1 relative overflow-hidden">
                            <p class="text-[10px] text-gray-400 font-bold uppercase tracking-wider">Civic Health Index</p>
                            <h3 class="text-2xl font-black text-white">78.4</h3>
                            <p class="text-[10px] text-gray-500 font-medium">Global average across all districts</p>
                        </div>
                        <div class="bg-[#0B111E] border border-gray-800 p-5 rounded-xl space-y-1 relative overflow-hidden">
                            <p class="text-[10px] text-gray-400 font-bold uppercase tracking-wider">Avg. Resolution Time</p>
                            <h3 class="text-2xl font-black text-white">4.2d</h3>
                            <p class="text-[10px] text-emerald-400 font-bold"><i class="fa-solid fa-arrow-trend-down mr-1"></i>-1.5 days from last month</p>
                        </div>
                        <div class="bg-[#0B111E] border border-gray-800 p-5 rounded-xl space-y-1 relative overflow-hidden">
                            <p class="text-[10px] text-gray-400 font-bold uppercase tracking-wider">Community Verify Rate</p>
                            <h3 class="text-2xl font-black text-emerald-400">92%</h3>
                            <p class="text-[10px] text-gray-500 font-medium">High accuracy crowdsourced data</p>
                        </div>
                    </div>

                    <div class="grid grid-cols-2 gap-6">
                        <div class="bg-[#0B111E] border border-gray-800 p-5 rounded-xl">
                            <h4 class="text-xs font-bold text-white uppercase tracking-wider text-gray-300 mb-4">District Performance Rankings</h4>
                            <div id="analytics-bar-chart-container" class="w-full min-h-[220px]"></div>
                        </div>
                        <div class="bg-[#0B111E] border border-gray-800 p-5 rounded-xl">
                            <h4 class="text-xs font-bold text-white uppercase tracking-wider text-gray-300 mb-4">Issue Distribution</h4>
                            <div id="analytics-donut-chart-container" class="w-full flex justify-center min-h-[220px]"></div>
                        </div>
                    </div>

                    <div class="bg-[#0B111E] border border-gray-800/80 rounded-xl overflow-hidden">
                        <div class="p-4 bg-gray-900/20 border-b border-gray-800 font-bold text-xs text-white uppercase tracking-wider"><i class="fa-solid fa-building-shield text-blue-400 mr-2"></i>Top Performing Departments</div>
                        <div class="divide-y divide-gray-800/60 text-xs">
                            <div class="flex justify-between items-center p-3.5 px-5">
                                <div class="flex items-center space-x-4"><span class="font-bold text-gray-500 w-4">01</span><span class="font-bold text-white">Waste Management Authority</span></div>
                                <div class="flex items-center space-x-6"><span class="bg-blue-500/10 text-blue-400 text-[10px] font-bold px-2 py-0.5 rounded">Excellence</span><span class="font-bold text-white w-8 text-right">98%</span><span class="text-emerald-400 font-bold text-[10px] w-24 text-right">+5% vs last month</span></div>
                            </div>
                            <div class="flex justify-between items-center p-3.5 px-5">
                                <div class="flex items-center space-x-4"><span class="font-bold text-gray-500 w-4">02</span><span class="font-bold text-white">Capital Development Authority (CDA)</span></div>
                                <div class="flex items-center space-x-6"><span class="bg-cyan-500/10 text-cyan-400 text-[10px] font-bold px-2 py-0.5 rounded">Good</span><span class="font-bold text-white w-8 text-right">85%</span><span class="text-emerald-400 font-bold text-[10px] w-24 text-right">+2% vs last month</span></div>
                            </div>
                            <div class="flex justify-between items-center p-3.5 px-5">
                                <div class="flex items-center space-x-4"><span class="font-bold text-gray-500 w-4">03</span><span class="font-bold text-white">Water & Sanitation Agency (WASA)</span></div>
                                <div class="flex items-center space-x-6"><span class="bg-indigo-500/10 text-indigo-400 text-[10px] font-bold px-2 py-0.5 rounded">Satisfactory</span><span class="font-bold text-white w-8 text-right">72%</span><span class="text-gray-500 font-bold text-[10px] w-24 text-right">--</span></div>
                            </div>
                            <div class="flex justify-between items-center p-3.5 px-5">
                                <div class="flex items-center space-x-4"><span class="font-bold text-gray-500 w-4">04</span><span class="font-bold text-white">Traffic Police Dept</span></div>
                                <div class="flex items-center space-x-6"><span class="bg-amber-500/10 text-amber-500 text-[10px] font-bold px-2 py-0.5 rounded">Requires Improvement</span><span class="font-bold text-white w-8 text-right">64%</span><span class="text-red-400 font-bold text-[10px] w-24 text-right">-2% vs last month</span></div>
                            </div>
                        </div>
                    </div>
                </div>

                <div id="mod-leaderboard" class="space-y-8 hidden max-w-4xl">
                    <div class="flex justify-between items-start">
                        <div class="space-y-1">
                            <h2 class="text-xl font-bold text-white tracking-tight">Citizen Leaderboard</h2>
                            <p class="text-xs text-gray-400">Rewarding our most active community members.</p>
                        </div>
                        <div class="bg-[#0B111E] border border-gray-800 p-2 rounded-xl flex items-center space-x-3 px-4">
                            <div class="text-right"><p class="text-[9px] text-gray-400 font-bold uppercase tracking-wider">Your Reputation</p><p class="text-xs font-black text-white">1,240 pts</p></div>
                            <div class="w-8 h-8 rounded-full bg-gradient-to-tr from-blue-600 to-indigo-500 flex items-center justify-center font-black text-white text-xs shadow-md">MY</div>
                        </div>
                    </div>

                    <div class="grid grid-cols-4 gap-4 bg-[#0B111E] border border-gray-800 p-4 rounded-xl text-center">
                        <div class="p-2 border-r border-gray-800/80"><p class="text-[9px] text-gray-400 font-bold uppercase tracking-wider mb-1">Submit Report</p><div class="text-blue-400 font-black text-sm">+10</div></div>
                        <div class="p-2 border-r border-gray-800/80"><p class="text-[9px] text-gray-400 font-bold uppercase tracking-wider mb-1">Verified Report</p><div class="text-cyan-400 font-black text-sm">+25</div></div>
                        <div class="p-2 border-r border-gray-800/80"><p class="text-[9px] text-gray-400 font-bold uppercase tracking-wider mb-1">Issue Resolved</p><div class="text-emerald-400 font-black text-sm">+50</div></div>
                        <div class="p-2"><p class="text-[9px] text-gray-400 font-bold uppercase tracking-wider mb-1">Weekly Top 10</p><div class="text-purple-400 font-black text-sm">+500</div></div>
                    </div>

                    <div class="bg-[#0B111E] border border-gray-800 rounded-xl overflow-hidden shadow-xl">
                        <div class="p-4 bg-gray-900/30 border-b border-gray-800 font-bold text-xs text-white uppercase tracking-wider flex items-center"><i class="fa-solid fa-star text-amber-400 mr-2 animate-bounce"></i>Top Community Contributors</div>
                        <div class="divide-y divide-gray-800 text-xs">
                            <div class="flex justify-between items-center p-4 px-6 hover:bg-gray-900/10 transition">
                                <div class="flex items-center space-x-4">
                                    <span class="font-extrabold text-amber-400 text-sm w-4 text-center">1</span>
                                    <div class="w-8 h-8 rounded-full bg-gradient-to-tr from-yellow-500 to-amber-300 flex items-center justify-center font-black text-slate-900 text-xs">ZA</div>
                                    <div><p class="font-bold text-white text-xs">Zeeshan Ahmed</p><p class="text-[10px] text-blue-400 font-bold uppercase">Civic Champion</p></div>
                                </div>
                                <div class="text-right"><p class="font-bold text-white">142 Reports</p><p class="text-[10px] text-gray-500 font-medium">4,850 Reputation</p></div>
                            </div>
                            <div class="flex justify-between items-center p-4 px-6 hover:bg-gray-900/10 transition">
                                <div class="flex items-center space-x-4">
                                    <span class="font-extrabold text-slate-400 text-sm w-4 text-center">2</span>
                                    <div class="w-8 h-8 rounded-full bg-gradient-to-tr from-gray-400 to-slate-200 flex items-center justify-center font-black text-slate-900 text-xs">SM</div>
                                    <div><p class="font-bold text-white text-xs">Sara Malik</p><p class="text-[10px] text-cyan-400 font-bold uppercase">City Guardian</p></div>
                                </div>
                                <div class="text-right"><p class="font-bold text-white">98 Reports</p><p class="text-[10px] text-gray-500 font-medium">4,200 Reputation</p></div>
                            </div>
                            <div class="flex justify-between items-center p-4 px-6 hover:bg-gray-900/10 transition">
                                <div class="flex items-center space-x-4">
                                    <span class="font-extrabold text-amber-700 text-sm w-4 text-center">3</span>
                                    <div class="w-8 h-8 rounded-full bg-gradient-to-tr from-amber-700 to-orange-400 flex items-center justify-center font-black text-slate-900 text-xs">OF</div>
                                    <div><p class="font-bold text-white text-xs">Omar Farooq</p><p class="text-[10px] text-emerald-400 font-bold uppercase">Problem Solver</p></div>
                                </div>
                                <div class="text-right"><p class="font-bold text-white">112 Reports</p><p class="text-[10px] text-gray-500 font-medium">3,800 Reputation</p></div>
                            </div>
                            <div class="flex justify-between items-center p-4 px-6 hover:bg-gray-900/10 transition">
                                <div class="flex items-center space-x-4">
                                    <span class="font-bold text-gray-500 text-xs w-4 text-center">4</span>
                                    <div class="w-8 h-8 rounded-full bg-gradient-to-tr from-teal-600 to-cyan-500 flex items-center justify-center font-black text-slate-900 text-xs">HK</div>
                                    <div><p class="font-bold text-white text-xs">Hina Khan</p><p class="text-[10px] text-purple-400 font-bold uppercase">Community Hero</p></div>
                                </div>
                                <div class="text-right"><p class="font-bold text-white">84 Reports</p><p class="text-[10px] text-gray-500 font-medium">3,100 Reputation</p></div>
                            </div>
                            <div class="flex justify-between items-center p-4 px-6 hover:bg-gray-900/10 transition">
                                <div class="flex items-center space-x-4">
                                    <span class="font-bold text-gray-500 text-xs w-4 text-center">5</span>
                                    <div class="w-8 h-8 rounded-full bg-gradient-to-tr from-blue-700 to-indigo-500 flex items-center justify-center font-black text-slate-900 text-xs">BS</div>
                                    <div><p class="font-bold text-white text-xs">Bilal Sheikh</p><p class="text-[10px] text-gray-400 font-bold uppercase">Active Citizen</p></div>
                                </div>
                                <div class="text-right"><p class="font-bold text-white">67 Reports</p><p class="text-[10px] text-gray-500 font-medium">2,450 Reputation</p></div>
                            </div>
                        </div>
                    </div>
                </div>

                <div id="mod-assistant" class="space-y-6 hidden h-full flex flex-col max-w-3xl mx-auto">
                    <div class="flex justify-between items-center shrink-0">
                        <div class="space-y-1">
                            <h2 class="text-xl font-bold text-white tracking-tight">AI Civic Assistant</h2>
                            <p class="text-xs text-gray-400">Multilingual support for reporting and city information.</p>
                        </div>
                        <div class="bg-[#0B111E] p-1 rounded-lg border border-gray-800 flex text-[10px] font-bold">
                            <button class="bg-gray-800 px-3 py-1.5 rounded-md text-white">English</button>
                            <button class="px-3 py-1.5 text-gray-500 hover:text-white transition">اردو</button>
                        </div>
                    </div>

                    <div class="flex-1 bg-[#0B111E] border border-gray-800 rounded-xl p-5 flex flex-col justify-between overflow-hidden min-h-[380px]">
                        <div id="conversational-chat-thread-zone" class="flex-1 overflow-y-auto space-y-4 pr-1 custom-scrollbar">
                            <div class="flex items-start space-x-3 max-w-[85%]">
                                <div class="bg-blue-600 p-2 rounded-lg text-white shrink-0 text-xs"><i class="fa-solid fa-robot"></i></div>
                                <div class="bg-[#1E293B] p-3 rounded-xl rounded-tl-none text-xs text-gray-100 leading-relaxed font-medium">
                                    Hello! I am CivicLens AI. I can help you report issues or check statuses in English and Urdu.
                                </div>
                            </div>
                        </div>

                        <div class="mt-4 pt-4 border-t border-gray-800 flex items-center space-x-3 shrink-0">
                            <input id="chat-thread-user-text-input" type="text" placeholder="Describe your issue or ask a question..." class="flex-1 bg-[#060913] border border-gray-800 rounded-lg p-3 text-xs focus:outline-none focus:border-blue-500 font-medium text-white placeholder-gray-600 transition" onkeydown="if(event.key === 'Enter') handleChatSubmissionEvent()">
                            <button class="p-3 bg-gray-800/80 hover:bg-gray-700 text-gray-400 hover:text-white rounded-lg text-xs transition"><i class="fa-solid fa-microphone"></i></button>
                            <button onclick="handleChatSubmissionEvent()" class="p-3 bg-blue-600 hover:bg-blue-700 text-white rounded-lg text-xs transition"><i class="fa-solid fa-paper-plane"></i></button>
                        </div>
                    </div>
                </div>

            </div>
        </div>

    </div>

    <script>
        let leafMapObj = null;
        let mapMarkersCollectionGroup = null;
        let isDashboardChartRendered = false;

        // View Layout Module Lifecycle Coordinator Router Switches
        function activateAppWorkspace(targetModule) {
            document.getElementById('view-hero-landing').classList.add('hidden');
            switchActiveTab(targetModule);
        }

        function switchActiveTab(moduleKey) {
            const modulesList = ['dashboard', 'report-issue', 'civic-map', 'analytics', 'leaderboard', 'assistant'];
            modulesList.forEach(m => {
                document.getElementById(`mod-${m}`).classList.add('hidden');
                document.getElementById(`nav-${m}`).classList.remove('sidebar-item-active');
            });

            document.getElementById(`mod-${moduleKey}`).classList.remove('hidden');
            document.getElementById(`nav-${moduleKey}`).classList.add('sidebar-item-active');

            if (moduleKey === 'civic-map') {
                setTimeout(() => { executeLeafletGeospatialInitialization(); }, 150);
            }
        }

        // Initialize Geospatial Visualization Canvas Canvas Canvas
        function executeLeafletGeospatialInitialization() {
            if (leafMapObj !== null) {
                leafMapObj.invalidateSize();
                return;
            }
            // Pakistan capital grid focus arrays matching video frame reference target coordinates
            leafMapObj = L.map('map-workspace-canvas', {zoomControl: false}).setView([33.6844, 73.0479], 13);
            
            // CartoDB premium dark system mapping layer matrix tiles
            L.tileLayer('https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png', {
                attribution: '&copy; CARTO'
            }).addTo(leafMapObj);

            mapMarkersCollectionGroup = L.layerGroup().addTo(leafMapObj);
        }

        // Dashboard Seed Automation Logic
        function triggerDashboardMockDataHydration() {
            document.getElementById('dash-kpi-total').innerText = "12";
            document.getElementById('dash-kpi-pending').innerText = "9";
            document.getElementById('dash-kpi-resolved').innerText = "3";
            document.getElementById('dash-kpi-critical').innerText = "3";

            // Render matching activity items arrays right down below
            document.getElementById('dashboard-activity-stream-zone').innerHTML = `
                <div class="space-y-2.5 text-left max-w-3xl mx-auto">
                    <div class="bg-[#131B2E] p-3 rounded-lg border border-gray-800 flex justify-between items-center text-xs">
                        <div class="flex items-center space-x-3"><span class="w-2 h-2 rounded-full bg-red-500"></span><span class="text-white font-bold">New Critical Water Leakage Reported</span></div>
                        <span class="text-gray-500 font-medium text-[10px]">Just now</span>
                    </div>
                    <div class="bg-[#131B2E] p-3 rounded-lg border border-gray-800 flex justify-between items-center text-xs">
                        <div class="flex items-center space-x-3"><span class="w-2 h-2 rounded-full bg-blue-500"></span><span class="text-white font-bold">Streetlight Hazard routed to Road Authority</span></div>
                        <span class="text-gray-500 font-medium text-[10px]">5 mins ago</span>
                    </div>
                </div>`;

            if(!isDashboardChartRendered) {
                document.getElementById('dashboard-velocity-chart-wrapper').innerHTML = "";
                new ApexCharts(document.querySelector("#dashboard-velocity-chart-wrapper"), {
                    series: [{ name: 'reports', data: [40, 48, 65, 52, 88, 42, 35] }],
                    chart: { type: 'line', height: 210, toolbar: {show: false}, background: 'transparent' },
                    stroke: { curve: 'smooth', width: 3, colors: ['#3B82F6'] },
                    fill: { type: 'gradient', gradient: { shadeIntensity: 1, opacityFrom: 0.3, opacityTo: 0.01, shade: 'dark' } },
                    theme: { mode: 'dark' },
                    xaxis: { categories: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'], labels: { style: { fontSize: '10px' } } },
                    yaxis: { labels: { style: { fontSize: '10px' } } },
                    grid: { borderColor: '#1e293b', strokeDashArray: 4 },
                    markers: { size: 5, colors: ['#3B82F6'], strokeWidth: 0 }
                }).render();
                isDashboardChartRendered = true;
            }
        }

        // Mock Reporter File Handling Simulation Loop Controller
        function simulateFileAttachmentFlow() {
            document.getElementById('invisible-file-broker').click();
        }

        function processLocalReportFileMock() {
            document.getElementById('evidence-label-prompt').innerText = "Evidence_Capture_094.png Attached";
            document.getElementById('ai-scan-status-feedback-node').innerHTML = `
                <div class="space-y-2 text-left font-sans text-xs">
                    <p class="text-emerald-400 font-bold flex items-center"><i class="fa-solid fa-circle-check mr-1.5"></i>Scan Complete</p>
                    <p class="text-white"><b class="text-gray-400">Detected:</b> Structural Infrastructure Flaw</p>
                    <p class="text-white"><b class="text-gray-400">Confidence Score:</b> 94.2%</p>
                </div>`;
        }

        function dispatchReporterPayload() {
            alert("Report successfully cataloged inside the CivicLens analytics pipe.");
            document.getElementById('evidence-label-prompt').innerText = "Upload or Take Photo";
            document.getElementById('report-input-landmark').value = "";
            document.getElementById('report-input-desc').value = "";
            document.getElementById('ai-scan-status-feedback-node').innerText = "Engine Idle. Awaiting Media Attachment.";
        }

        // Hydrating Map Coordinates System Logic Components
        function hydrateMapWorkspaceCoordinates() {
            if(!mapMarkersCollectionGroup) return;
            mapMarkersCollectionGroup.clearLayers();

            const analyticalPoints = [
                { lat: 33.6938, lng: 73.0383, header: "Broken streetlight", rank: "Low", context: "I-9/4 Sector, Islamabad", hex: "#3B82F6" },
                { lat: 33.6892, lng: 73.0512, header: "Water leakage", rank: "Critical", context: "F-10/2 Neighborhood main grid", hex: "#EF4444" },
                { lat: 33.7121, lng: 73.0645, header: "Traffic signal failure", rank: "Medium", context: "Zero Point Interchange", hex: "#F59E0B" },
                { lat: 33.6741, lng: 73.0711, header: "Sewage problem", rank: "Critical", context: "I-8 Markaz Square, Public Sector", hex: "#EF4444" }
            ];

            let cumulativeStreamTemplateHTML = "";
            let totalCriticalAccentsCount = 0;

            analyticalPoints.forEach(pt => {
                if(pt.rank === 'Critical') totalCriticalAccentsCount++;
                
                L.circleMarker([pt.lat, pt.lng], {
                    radius: 7,
                    fillColor: pt.hex,
                    color: "#ffffff",
                    weight: 1,
                    opacity: 1,
                    fillOpacity: 0.9
                }).addTo(mapMarkersCollectionGroup).bindPopup(`<div class="text-xs font-sans font-bold text-slate-900">${pt.header}</div><div class="text-[10px] font-sans text-slate-600">${pt.context}</div>`);

                cumulativeStreamTemplateHTML += `
                    <div class="bg-[#131B2E] p-3 rounded-lg text-left border border-gray-800 space-y-1 text-xs">
                        <div class="flex justify-between items-center">
                            <span class="font-bold text-white text-xs">${pt.header}</span>
                            <span class="text-[9px] font-black font-mono px-2 py-0.5 rounded ${pt.rank === 'Critical' ? 'bg-red-500/10 text-red-400' : pt.rank === 'Medium' ? 'bg-amber-500/10 text-amber-400' : 'bg-blue-500/10 text-blue-400'}">${pt.rank.toUpperCase()}</span>
                        </div>
                        <p class="text-[11px] text-gray-400 font-medium">${pt.context}</p>
                    </div>`;
            });

            document.getElementById('map-spatial-stream-container').innerHTML = cumulativeStreamTemplateHTML;
            document.getElementById('map-stream-badge-showing').innerText = analyticalPoints.length;
            document.getElementById('map-stream-badge-critical').innerText = totalCriticalAccentsCount;
        }

        // Interactive AI Assistant Message Broker Pipeline Controller Loop
        function handleChatSubmissionEvent() {
            const inputFieldEl = document.getElementById('chat-thread-user-text-input');
            const userStringQuery = inputFieldEl.value.trim();
            if(!userStringQuery) return;

            const boxThreadZone = document.getElementById('conversational-chat-thread-zone');

            // Append User Chat Output Node
            const userBubbleSnippet = `
                <div class="flex items-start space-x-3 max-w-[85%] ml-auto justify-end">
                    <div class="bg-blue-600 p-3 rounded-xl rounded-tr-none text-xs text-white leading-relaxed font-medium">
                        ${userStringQuery}
                    </div>
                </div>`;
            boxThreadZone.insertAdjacentHTML('beforeend', userBubbleSnippet);
            inputFieldEl.value = "";
            boxThreadZone.scrollTop = boxThreadZone.scrollHeight;

            // Generate exact interactive matching prompt frames seen inside validation video logs
            setTimeout(() => {
                let dynamicMachineResponseText = "I am processing your query to analyze infrastructure metrics contextually across available systemic nodes.";
                
                if(userStringQuery.toLowerCase().includes('street') || userStringQuery.toLowerCase().includes('light')) {
                    dynamicMachineResponseText = "As CivicLens AI, I can assist you with reporting a broken street light. To help us process your report effectively, could you please provide the exact location of the faulty street light?";
                }

                const modelBubbleSnippet = `
                    <div class="flex items-start space-x-3 max-w-[85%] pt-2">
                        <div class="bg-blue-600 p-2 rounded-lg text-white shrink-0 text-xs"><i class="fa-solid fa-robot"></i></div>
                        <div class="bg-[#1E293B] p-3 rounded-xl rounded-tl-none text-xs text-gray-100 leading-relaxed font-medium">
                            ${dynamicMachineResponseText}
                        </div>
                    </div>`;
                boxThreadZone.insertAdjacentHTML('beforeend', modelBubbleSnippet);
                boxThreadZone.scrollTop = boxThreadZone.scrollHeight;
            }, 800);
        }

        // Global High-Fidelity Secondary Graph Initializations
        window.addEventListener('DOMContentLoaded', () => {
            // Analytics District Performance Horizontal Bar Frame Initialization
            new ApexCharts(document.querySelector("#analytics-bar-chart-container"), {
                series: [{ data: [95, 80, 72, 64, 45] }],
                chart: { type: 'bar', height: 210, toolbar: {show: false} },
                plotOptions: { bar: { horizontal: true, barHeight: '52%', borderRadius: 3 } },
                colors: ['#3B82F6'],
                theme: { mode: 'dark' },
                xaxis: { categories: ['F-8, Islamabad', 'G-10, Islamabad', 'Gulberg, Lahore', 'DHA 5, Karachi', 'University Rd, Peshawar'], labels: { style: { fontSize: '9px' } } },
                yaxis: { labels: { style: { fontSize: '9px' } } },
                grid: { borderColor: '#1e293b' }
            }).render();

            // Analytics Core Issue Pie/Donut Metric Matrix Component Initialization
            new ApexCharts(document.querySelector("#analytics-donut-chart-container"), {
                series: [35, 25, 20, 15, 5],
                chart: { type: 'donut', height: 210 },
                labels: ['Potholes', 'Garbage', 'Water Leakage', 'Sewage', 'Others'],
                colors: ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#6B7280'],
                theme: { mode: 'dark' },
                legend: { position: 'bottom', labels: { colors: '#9CA3AF' }, fontSize: '10px' }
            }).render();
        });
    </script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def serve_prototype_interface():
    return HTML_CONTENT

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)