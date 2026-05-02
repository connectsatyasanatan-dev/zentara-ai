import asyncio
import argparse
import sys
import os
import asyncpg
from typing import List, Tuple

# Enable relative imports to src.core.config
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from src.core.config import settings

# ANSI color codes for terminal
GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
RESET = '\033[0m'
BLUE = '\033[94m'

async def check_connection(sys_url: str):
    try:
        conn = await asyncpg.connect(sys_url)
        await conn.close()
        print(f"{GREEN}✓ Successfully connected to PostgreSQL server.{RESET}")
        return True
    except ConnectionRefusedError:
        print(f"{RED}✗ Could not connect to PostgreSQL server at {settings.db.host}:{settings.db.port}. Is it running?{RESET}")
        return False
    except Exception as e:
        print(f"{RED}✗ Error connecting to PostgreSQL: {e}{RESET}")
        return False

async def setup_database(sys_url: str, db_name: str, verbose: bool):
    conn = await asyncpg.connect(sys_url)
    
    # Check if database exists
    exists = await conn.fetchval(f"SELECT 1 FROM pg_database WHERE datname = '{db_name}'")
    if not exists:
        if verbose: print(f"{YELLOW}Creating database '{db_name}'...{RESET}")
        # Cannot run CREATE DATABASE in a transaction block
        await conn.execute(f'CREATE DATABASE {db_name}')
        print(f"{GREEN}✓ Database '{db_name}' created.{RESET}")
    else:
        print(f"{BLUE}ℹ Database '{db_name}' already exists.{RESET}")
        
    await conn.close()

async def setup_schema_and_tables(db_url: str, schema_name: str, verbose: bool):
    conn = await asyncpg.connect(db_url)
    
    # Create schema
    await conn.execute(f"CREATE SCHEMA IF NOT EXISTS {schema_name}")
    print(f"{GREEN}✓ Schema '{schema_name}' created/verified.{RESET}")
    
    # Set search path
    await conn.execute(f"SET search_path TO {schema_name}, public")
    
    # Define tables and constraints
    tables_sql = [
        """
        CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
        """,
        """
        CREATE TABLE IF NOT EXISTS users (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            email VARCHAR(255) NOT NULL UNIQUE,
            username VARCHAR(100) NOT NULL UNIQUE CHECK (length(username) >= 3),
            password_hash VARCHAR(255) NOT NULL,
            full_name VARCHAR(200),
            account_type VARCHAR(20) DEFAULT 'free' CHECK (account_type IN ('free', 'pro', 'enterprise', 'admin')),
            account_status VARCHAR(20) DEFAULT 'active' CHECK (account_status IN ('active', 'suspended', 'deleted', 'pending')),
            email_verified BOOLEAN DEFAULT false,
            avatar_url TEXT,
            last_login_at TIMESTAMPTZ,
            created_at TIMESTAMPTZ DEFAULT NOW(),
            updated_at TIMESTAMPTZ DEFAULT NOW(),
            deleted_at TIMESTAMPTZ
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS conversations (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            title VARCHAR(255) DEFAULT 'New Conversation',
            mode VARCHAR(20) DEFAULT 'auto' CHECK (mode IN ('auto','code','learning','creative','research')),
            status VARCHAR(20) DEFAULT 'active' CHECK (status IN ('active','archived','deleted')),
            message_count INTEGER DEFAULT 0,
            total_tokens_used BIGINT DEFAULT 0,
            context_data JSONB,
            is_pinned BOOLEAN DEFAULT false,
            is_shared BOOLEAN DEFAULT false,
            share_token UUID DEFAULT uuid_generate_v4(),
            created_at TIMESTAMPTZ DEFAULT NOW(),
            updated_at TIMESTAMPTZ DEFAULT NOW(),
            archived_at TIMESTAMPTZ
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS messages (
            id BIGSERIAL PRIMARY KEY,
            conversation_id UUID NOT NULL REFERENCES conversations(id) ON DELETE CASCADE,
            user_id UUID NOT NULL REFERENCES users(id),
            role VARCHAR(20) NOT NULL CHECK (role IN ('user','assistant','system','tool')),
            content TEXT NOT NULL,
            model_used VARCHAR(100),
            provider VARCHAR(50),
            tokens_input INTEGER DEFAULT 0,
            tokens_output INTEGER DEFAULT 0,
            response_time_ms INTEGER,
            temperature DECIMAL(3,2),
            metadata JSONB,
            is_edited BOOLEAN DEFAULT false,
            is_deleted BOOLEAN DEFAULT false,
            created_at TIMESTAMPTZ DEFAULT NOW()
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS api_usage_logs (
            id BIGSERIAL PRIMARY KEY,
            user_id UUID REFERENCES users(id) ON DELETE SET NULL,
            conversation_id UUID REFERENCES conversations(id) ON DELETE SET NULL,
            message_id BIGINT REFERENCES messages(id) ON DELETE SET NULL,
            provider VARCHAR(50) NOT NULL,
            model_name VARCHAR(100) NOT NULL,
            tokens_input INTEGER DEFAULT 0,
            tokens_output INTEGER DEFAULT 0,
            total_tokens BIGINT GENERATED ALWAYS AS (tokens_input + tokens_output) STORED,
            response_time_ms INTEGER,
            status VARCHAR(20) CHECK (status IN ('success','error','rate_limited','timeout')),
            status_code INTEGER,
            error_message TEXT,
            cost_estimate DECIMAL(10,6) DEFAULT 0.000000,
            request_ip INET,
            user_agent TEXT,
            created_at TIMESTAMPTZ DEFAULT NOW()
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS model_configs (
            id SERIAL PRIMARY KEY,
            provider VARCHAR(50) NOT NULL,
            model_name VARCHAR(100) NOT NULL,
            display_name VARCHAR(200),
            is_active BOOLEAN DEFAULT true,
            max_tokens INTEGER DEFAULT 2048,
            default_temperature DECIMAL(3,2) DEFAULT 0.70,
            supports_streaming BOOLEAN DEFAULT true,
            supported_modes JSONB,
            priority INTEGER DEFAULT 0,
            created_at TIMESTAMPTZ DEFAULT NOW(),
            updated_at TIMESTAMPTZ DEFAULT NOW(),
            UNIQUE (provider, model_name)
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS rate_limits (
            id SERIAL PRIMARY KEY,
            user_id UUID REFERENCES users(id) ON DELETE CASCADE,
            provider VARCHAR(50) NOT NULL,
            request_count INTEGER DEFAULT 0,
            token_count BIGINT DEFAULT 0,
            window_type VARCHAR(10) CHECK (window_type IN ('minute','hour','day')),
            window_start TIMESTAMPTZ NOT NULL,
            window_end TIMESTAMPTZ NOT NULL,
            is_limited BOOLEAN DEFAULT false,
            created_at TIMESTAMPTZ DEFAULT NOW(),
            UNIQUE (user_id, provider, window_type, window_start)
        );
        """,
        """
        CREATE TABLE IF NOT EXISTS message_feedback (
            id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
            message_id BIGINT NOT NULL REFERENCES messages(id) ON DELETE CASCADE,
            user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            rating SMALLINT CHECK (rating BETWEEN 1 AND 5),
            feedback_type VARCHAR(50) CHECK (feedback_type IN ('helpful','not_helpful','inaccurate','harmful','other')),
            comment TEXT,
            created_at TIMESTAMPTZ DEFAULT NOW(),
            UNIQUE (message_id, user_id)
        );
        """
    ]
    
    # Indexes
    indexes_sql = [
        "CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);",
        "CREATE INDEX IF NOT EXISTS idx_users_username ON users(username);",
        "CREATE INDEX IF NOT EXISTS idx_conversations_user_id ON conversations(user_id);",
        "CREATE INDEX IF NOT EXISTS idx_conversations_user_updated ON conversations(user_id, updated_at DESC);",
        "CREATE INDEX IF NOT EXISTS idx_messages_conv_id ON messages(conversation_id);",
        "CREATE INDEX IF NOT EXISTS idx_messages_created ON messages(created_at);",
    ]

    # Execute all
    for table_q in tables_sql:
        if verbose: print(f"{YELLOW}Executing:{RESET} {table_q.strip().splitlines()[0][:50]}...")
        await conn.execute(table_q)
    print(f"{GREEN}✓ Tables created successfully.{RESET}")

    for idx_q in indexes_sql:
        await conn.execute(idx_q)
    print(f"{GREEN}✓ Indexes created successfully.{RESET}")
    
    # Insert seed data for model_configs
    seed_configs = [
        ("groq", "llama-3.3-70b-versatile", "Llama 3.3 70B Versatile", '["auto", "creative"]'),
        ("groq", "mixtral-8x7b-32768", "Mixtral 8x7B (Groq)", '["auto", "research"]'),
        ("gemini", "gemini-1.5-flash", "Gemini 1.5 Flash", '["auto", "learning"]'),
        ("gemini", "gemini-1.5-pro", "Gemini 1.5 Pro", '["auto", "code", "research"]'),
        ("deepseek", "deepseek-chat", "DeepSeek Chat", '["auto", "creative"]'),
        ("deepseek", "deepseek-coder", "DeepSeek Coder", '["code"]'),
        ("huggingface", "mistral-7b-instruct", "Mistral 7B Instruct", '["auto"]')
    ]
    
    for provider, model_name, display_name, modes in seed_configs:
        await conn.execute(f"""
            INSERT INTO model_configs (provider, model_name, display_name, supported_modes)
            VALUES ($1, $2, $3, $4::jsonb)
            ON CONFLICT (provider, model_name) DO NOTHING;
        """, provider, model_name, display_name, modes)
    
    print(f"{GREEN}✓ Default model configurations seeded.{RESET}")
    
    await conn.close()

async def main():
    parser = argparse.ArgumentParser(description="Zentara AI Database Setup Script")
    parser.add_argument("--force", action="store_true", help="Skip confirmation prompt")
    parser.add_argument("--verbose", action="store_true", help="Show detailed output")
    parser.add_argument("--env-file", type=str, help="Custom .env file path")
    args = parser.parse_args()

    print(f"{BLUE}Starting Zentara AI Database Setup...{RESET}")
    print("=" * 40)
    
    # If not forced, prompt
    if not args.force:
        confirm = input(f"{YELLOW}This will create databases and tables. Continue? (y/n): {RESET}")
        if confirm.lower() not in ['y', 'yes']:
            print("Setup cancelled.")
            sys.exit(0)
    
    # To connect to postgres server to create db, we connect to the 'postgres' db
    # We construct a URL without the specific database name.
    encoded_pw = settings.db.encoded_password
    sys_url = f"postgresql://{settings.db.user}:{encoded_pw}@{settings.db.host}:{settings.db.port}/postgres"
    
    if not await check_connection(sys_url):
        sys.exit(1)
        
    try:
        await setup_database(sys_url, settings.db.name, args.verbose)
        
        # Now connect to the new database
        db_url = f"postgresql://{settings.db.user}:{encoded_pw}@{settings.db.host}:{settings.db.port}/{settings.db.name}"
        await setup_schema_and_tables(db_url, settings.db.schema_name, args.verbose)
        
        print("\n" + "=" * 40)
        print(f"{GREEN}SUCCESS: Database setup is complete.{RESET}")
    except Exception as e:
        print(f"\n{RED}An error occurred during setup: {e}{RESET}")
        if args.verbose:
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
