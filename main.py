from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from models.AI import calculate_combined_nutrition

app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def get_dashboard(request: Request):
    return templates.TemplateResponse("base.html", {"request":request})

@app.post("/filled_form", response_class=HTMLResponse)
async def product_form(request: Request):
    form_data = await request.form()

    products = []
    weights = []

    for key, value in form_data.items():
        if key.startswith("product_"):
            products.append(str(value).strip())
        elif key.startswith("weight_"):
            try:
                weights.append(float(value))
            except ValueError:
                weights.append(0.0)

    product_list = [{"name": products[i], "weight_g": weights[i]} for i in range(len(products))]
    results = calculate_combined_nutrition(product_list)
    
    return templates.TemplateResponse(
        "base.html", 
        {
            "request": request, 
            "results": results,
            "products": products,
            "weights": weights
        }
    )