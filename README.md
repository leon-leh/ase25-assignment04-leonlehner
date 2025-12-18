# SmartCater CLI Prototype

**FR:** View the list of ingredients for a selected meal  
**NFR:** Intuitive usability

## Demo (sample data + sample runs)

### 1 Create sample data 
```bash
py smart_cater.py init-sample-data
```

### 2 List meals
```bash
py smart_cater.py list-meals
```

### 3 Show ingredients
By meal id:
```bash
py smart_cater.py show-ingredients --meal-id M-001
```

By exact name:
```bash
py smart_cater.py show-ingredients --name "Quick Pasta Alfredo"
```

## Project structure

- `smartcater/smart_cater.py` – CLI entrypoint + commands
- `smartcater/data.py` – sample data generation + loading into memory
- `smartcater/models.py` – dataclasses for meals/ingredients
- `smartcater/formatting.py` – output formatting 
- `sample_data/` – JSON sample dataset
