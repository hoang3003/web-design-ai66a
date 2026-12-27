# House Price Estimator API

A FastAPI coursework project with a browser form and a same-origin JSON API. The main demo accepts floor area, bedroom count, and location and returns a rounded estimate in Vietnamese dong.

## Results

The fixed rule returns **1,650,000,000 VND** for an area of 70, two bedrooms, and the default location. For the same input with `location=hanoi`, it returns **2,145,000,000 VND**. These are example API outputs calculated by the implemented rule.

## Problem Statement

Demonstrate how to connect an HTML form to a typed FastAPI endpoint and display the returned estimate in the browser.

## Dataset

The demonstration uses form inputs and fixed coefficients. It has no training dataset.

## Methodology

The service starts at 500,000,000 VND, adds 15,000,000 VND per unit of area and 50,000,000 VND per bedroom, then applies the location multiplier (1.3 for Hanoi, 1.25 for Ho Chi Minh City, and 1.0 otherwise). It rounds the result to the nearest million VND.

## Installation

Use Python 3.12. Run the commands from the repository root.

```bash
git clone https://github.com/hoang3003/web-design-ai66a.git
cd web-design-ai66a
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r backend/requirements.txt
```

## Usage

```bash
python -m uvicorn backend.main:app --reload
```

Open [the house price form](http://127.0.0.1:8000/static/house_form.html) or [the interactive API docs](http://127.0.0.1:8000/docs). The `location` query parameter defaults to `other`.

```bash
curl "http://127.0.0.1:8000/predict?area=70&bedrooms=2&location=hanoi"
```

## Repository Structure

| Path | Purpose |
| --- | --- |
| [`backend/main.py`](backend/main.py) | FastAPI routes and price rule |
| [`frontend/house_form.html`](frontend/house_form.html) | Browser form for the estimator |
| [`frontend/`](frontend/) | HTML, CSS, and JavaScript coursework |
| [`lab_week_7/`](lab_week_7/) | Separate API and frontend exercise |
| [`lab9/`](lab9/) | Separate SQLModel and Alembic exercise |

## Limitations

The fixed coefficients have no market calibration or reported accuracy. Use the app as a web and API demonstration. The separate coursework exercises have their own setup.
