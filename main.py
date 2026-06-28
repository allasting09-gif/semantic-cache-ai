from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from cache_engine import cache_engine

app = FastAPI(
    title="Semantic Cache Router AI 🧠⚡",
    description="Высокопроизводительный умный роутер и семантический кэш для LLM-инфраструктуры",
    version="1.0.0"
)

class QueryRequest(BaseModel):
    query: str

@app.get("/", response_class=HTMLResponse)
async def get_dashboard():
    html_content = """
    <!DOCTYPE html>
    <html lang="ru" class="notranslate" translate="no">
    <head>
        <meta charset="UTF-8">
        <meta name="google" content="notranslate">
        <title>Semantic Cache Router 🧠⚡</title>
        <link href="https://googleapis.com" rel="stylesheet">
        <style>
            body { background-color: #0b0f19; color: #f3f4f6; font-family: 'Space Grotesk', sans-serif; display: flex; justify-content: center; align-items: center; min-height: 100vh; margin: 0; }
            .panel { width: 90%; max-width: 650px; background: #1f2937; padding: 35px; border-radius: 12px; border: 1px solid #4b5563; box-shadow: 0 10px 25px rgba(0,0,0,0.3); }
            h1 { text-align: center; margin-bottom: 5px; color: #3b82f6; font-size: 2rem; }
            .sub { text-align: center; color: #9ca3af; margin-bottom: 30px; font-size: 0.9rem; }
            input { width: 100%; padding: 14px; background: #111827; border: 1px solid #4b5563; color: #fff; font-size: 1.1rem; box-sizing: border-box; border-radius: 6px; margin-bottom: 20px; }
            input:focus { outline: none; border-color: #10b981; }
            button { width: 100%; padding: 14px; background: #3b82f6; color: #fff; border: none; font-size: 1.1rem; font-weight: bold; cursor: pointer; border-radius: 6px; transition: background 0.2s; }
            button:hover { background: #2563eb; }
            .metrics-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-top: 25px; display: none; }
            .metric-card { background: #111827; padding: 15px; border-radius: 6px; border: 1px solid #374151; }
            .metric-label { font-size: 0.8rem; color: #9ca3af; text-transform: uppercase; }
            .metric-value { font-size: 1.3rem; font-weight: bold; margin-top: 5px; }
            #output { display: none; margin-top: 20px; background: #111827; padding: 20px; border-radius: 6px; border-left: 4px solid #10b981; line-height: 1.6; }
        </style>
    </head>
    <body>
        <div class="panel">
            <h1>Маршрутизатор семантического кэша 🧠⚡</h1>
            <div class="sub">[Узел оптимизации ИИ-инфраструктуры]</div>
            
            <input type="text" id="query" value="Что делать если украли карту?" placeholder="Введите ваш вопрос к ИИ...">
            <button onclick="sendQuery()">Отправить запрос к ИИ</button>
            
            <div class="metrics-grid" id="metrics">
                <div class="metric-card">
                    <div class="metric-label">Стратегия роутинга</div>
                    <div class="metric-value" id="strat" style="color: #10b981;">-</div>
                </div>
                <div class="metric-card">
                    <div class="metric-label">Задержка (Latency)</div>
                    <div class="metric-value" id="latency">-</div>
                </div>
            </div>
            <div id="output"></div>
        </div>

        <script>
            async function sendQuery() {
                const q = document.getElementById('query').value;
                const metrics = document.getElementById('metrics');
                const output = document.getElementById('output');
                
                if(!q) return;
                
                try {
                    const response = await fetch('/ask', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ query: q })
                    });
                    const data = await response.json();
                    
                    metrics.style.display = 'grid';
                    output.style.display = 'block';
                    
                    document.getElementById('strat').innerText = data.strategy;
                    document.getElementById('strat').style.color = data.strategy === 'SEMANTIC_CACHE_HIT' ? '#10b981' : '#f59e0b';
                    document.getElementById('latency').innerText = data.latency_ms + ' ms';
                    output.innerText = data.response;
                } catch (e) { alert('Ошибка сети'); }
            }
        </script>
    </body>
    </html>
    """
    return html_content

@app.post("/ask")
async def ask_endpoint(request: QueryRequest):
    """Эндпоинт умной маршрутизации запросов"""
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty.")
    try:
        return cache_engine.process_query(request.query)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8005, reload=True)
