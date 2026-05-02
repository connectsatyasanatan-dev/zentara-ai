import asyncio
import argparse
import sys
import os
import asyncpg

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from src.core.config import settings

RED = '\033[91m'
YELLOW = '\033[93m'
GREEN = '\033[92m'
RESET = '\033[0m'
BLUE = '\033[94m'

async def teardown_schema(db_url: str, schema_name: str, verbose: bool):
    try:
        conn = await asyncpg.connect(db_url)
        if verbose: print(f"{YELLOW}Dropping schema '{schema_name}' with CASCADE...{RESET}")
        
        # This will drop all tables inside the schema automatically
        await conn.execute(f"DROP SCHEMA IF EXISTS {schema_name} CASCADE;")
        print(f"{GREEN}✓ Schema '{schema_name}' and all tables dropped.{RESET}")
        await conn.close()
    except Exception as e:
        print(f"{RED}Error dropping schema: {e}{RESET}")

async def teardown_database(sys_url: str, db_name: str, verbose: bool):
    try:
        conn = await asyncpg.connect(sys_url)
        # Terminate other connections to the database so we can drop it
        await conn.execute(f"""
            SELECT pg_terminate_backend(pg_stat_activity.pid)
            FROM pg_stat_activity
            WHERE pg_stat_activity.datname = '{db_name}'
              AND pid <> pg_backend_pid();
        """)
        
        if verbose: print(f"{YELLOW}Dropping database '{db_name}'...{RESET}")
        await conn.execute(f"DROP DATABASE IF EXISTS {db_name};")
        print(f"{GREEN}✓ Database '{db_name}' dropped.{RESET}")
        await conn.close()
    except Exception as e:
        print(f"{RED}Error dropping database: {e}{RESET}")

async def main():
    parser = argparse.ArgumentParser(description="Zentara AI Database Teardown Script")
    parser.add_argument("--force", action="store_true", help="Skip confirmation prompt")
    parser.add_argument("--verbose", action="store_true", help="Show detailed output")
    parser.add_argument("--env-file", type=str, help="Custom .env file path")
    parser.add_argument("--drop-db", action="store_true", help="Also drop the entire database (requires sysadmin permissions)")
    args = parser.parse_args()

    print(f"{RED}WARNING: Zentara AI Database Teardown...{RESET}")
    print("=" * 40)
    
    if not args.force:
        msg = "drop the SCHEMA and ALL TABLES" if not args.drop_db else "drop the ENTIRE DATABASE"
        confirm = input(f"{YELLOW}This will {msg}. Are you completely sure? (y/n): {RESET}")
        if confirm.lower() not in ['y', 'yes']:
            print("Teardown cancelled.")
            sys.exit(0)
            
    encoded_pw = settings.db.encoded_password
    db_url = f"postgresql://{settings.db.user}:{encoded_pw}@{settings.db.host}:{settings.db.port}/{settings.db.name}"
    
    # Drop schema and tables
    await teardown_schema(db_url, settings.db.schema_name, args.verbose)
    
    if args.drop_db:
        # Connect to 'postgres' database to drop our target database
        sys_url = f"postgresql://{settings.db.user}:{encoded_pw}@{settings.db.host}:{settings.db.port}/postgres"
        await teardown_database(sys_url, settings.db.name, args.verbose)
        
    print(f"{GREEN}\nTeardown complete.{RESET}")

if __name__ == "__main__":
    asyncio.run(main())
