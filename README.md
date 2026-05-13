### Data Source

Dataset: [New York City Airbnb Open Data](https://www.kaggle.com/datasets/dgomonov/new-york-city-airbnb-open-data)
Download `AB_NYC_2019.csv` from Kaggle and place it in the `data/` folder:

project/
    data/
    app/
        extract.py
        transform.py
        load.py
        main.py
    sql/
        schema.sql
        queries.sql
    README.md
    .env


### Database Credentials

Create a .env file as shown, and update it like this

```python
DB_HOST=localhost
DB_PORT=5432
DB_NAME=airbnb
DB_USER=postgres
DB_PASSWORD=your_password
```

The database `airbnb` will be created automatically if not present.

### How to Run


If you use uv, run with
```bash
uv sync
uv run app/main.py
```

If not, do this
```bash
pip install psycopg2-binary
pip install python_dotenv
source venv/bin/activate
python app/main.py
```
