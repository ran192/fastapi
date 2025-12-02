from fastapi import FastAPI, Request, UploadFile, File, Form
from fastapi.responses import HTMLResponse, FileResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import shutil
import os
from auth import verify_api_key
from utils import SPSS_FUNCTIONS

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory="templates")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)
OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 首頁 - 輸入 API key
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request, "error": ""})

# 提交 API key
@app.post("/login", response_class=HTMLResponse)
async def login(request: Request, api_key: str = Form(...)):
    try:
        user_key = verify_api_key(api_key)
        return templates.TemplateResponse(
            "SPSS_functions.html",
            {
                "request": request,
                "api_key": user_key,
                "functions": SPSS_FUNCTIONS.keys()
            }
        )
    except Exception as e:
        return templates.TemplateResponse("index.html", {"request": request, "error": str(e)})

# 上傳檔案並執行功能
@app.post("/run_function", response_class=HTMLResponse)
async def run_function(
    request: Request,
    api_key: str = Form(...),
    function_name: str = Form(...),
    file: UploadFile = File(...)
):
    user_key = verify_api_key(api_key)
    if function_name not in SPSS_FUNCTIONS:
        return HTMLResponse(f"功能 {function_name} 不存在")

    # 儲存上傳檔案
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # 執行功能
    func_class = SPSS_FUNCTIONS[function_name]()
    func_class.load_file_from_path(file_path)

    try:
        # 根據功能自動決定參數
        if function_name == "reliability":
            output_path = func_class.run_process()
        elif function_name == "merge":
            output_path = func_class.run_process()
        elif function_name == "transformation":
            # 範例: 將所有列轉換為相同 mapping (可自行修改)
            output_path = func_class.run_process(columns=func_class.df.columns, mapping={})
        elif function_name == "one_sample":
            output_path = func_class.run_process(value_cols=func_class.df.columns)
        elif function_name == "independent":
            # 範例使用第一欄為 group
            group_col = func_class.df.columns[0]
            value_cols = func_class.df.columns[1:]
            output_path = func_class.run_process(group_col=group_col, value_cols=value_cols)
        elif function_name == "paired":
            target_cols = func_class.df.columns
            output_path = func_class.run_process(target_cols=target_cols)
        else:
            return HTMLResponse(f"功能 {function_name} 尚未支援")
    except Exception as e:
        return HTMLResponse(f"執行功能失敗: {str(e)}")

    # 下載結果
    return FileResponse(path=output_path, filename=os.path.basename(output_path), media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")

if __name__ == "__main__":
    import uvicorn
    print("啟動 FastAPI 服務，請打開瀏覽器 http://localhost:8000")
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
