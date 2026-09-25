from pathlib import Path
from dotenv import load_dotenv
from app import create_app , db

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

app = create_app()

if __name__ == "__main__" :
	app.run(debug=True)