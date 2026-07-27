from pathlib import Path

#   Setando Base diretória 
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "db_configs"

#   Concatenando paths (antigo os.path.join())
DB_NOME =  DB_PATH / "database.db"
SQUEMA_NOME =  DB_PATH / "squema.sql"
SEED_NOME =  DB_PATH / "seed.sql"