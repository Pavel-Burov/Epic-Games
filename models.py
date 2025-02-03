import asyncpg
from datetime import datetime
from config import get_config


class Database:
    _pool = None

    @classmethod
    async def get_pool(cls):
        """Get or create database connection pool"""
        if cls._pool is None:
            config = get_config()
            cls._pool = await asyncpg.create_pool(**config.DB_CONFIG)
        return cls._pool

    @classmethod
    async def close_pool(cls):
        """Close database connection pool"""
        if cls._pool:
            await cls._pool.close()
            cls._pool = None

    @classmethod
    async def create_tables(cls):
        """Create database tables"""
        pool = await cls.get_pool()
        async with pool.acquire() as conn:
            # Create domains table
            await conn.execute('''
                CREATE TABLE IF NOT EXISTS domains (
                    id SERIAL PRIMARY KEY,
                    name VARCHAR(255) NOT NULL UNIQUE,
                    influencer_id INTEGER NOT NULL,
                    is_active BOOLEAN DEFAULT true,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
                );
            ''')

            # Create influencers table
            await conn.execute('''
                CREATE TABLE IF NOT EXISTS influencers (
                    id SERIAL PRIMARY KEY,
                    telegram_id BIGINT NOT NULL UNIQUE,
                    username VARCHAR(255),
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
                );
            ''')

            # Create accounts table
            await conn.execute('''
                CREATE TABLE IF NOT EXISTS accounts (
                    id SERIAL PRIMARY KEY,
                    email VARCHAR(255) NOT NULL,
                    password VARCHAR(255) NOT NULL,
                    domain_name VARCHAR(255) NOT NULL,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (domain_name) REFERENCES domains(name)
                );
            ''')

            # Create domain_visits table
            await conn.execute('''
                CREATE TABLE IF NOT EXISTS domain_visits (
                    id SERIAL PRIMARY KEY,
                    domain_id INTEGER NOT NULL,
                    ip_address VARCHAR(45) NOT NULL,
                    country_code VARCHAR(2),
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (domain_id) REFERENCES domains(id)
                );
            ''')

    @classmethod
    async def get_domain_info(cls, domain_name: str):
        """Get domain information"""
        pool = await cls.get_pool()
        async with pool.acquire() as conn:
            return await conn.fetchrow('''
                SELECT d.id, d.name, d.is_active, i.id as influencer_id, i.telegram_id
                FROM domains d
                LEFT JOIN influencers i ON d.influencer_id = i.id
                WHERE d.name = $1
            ''', domain_name)

    @classmethod
    async def log_visit(cls, domain_id: int, ip_address: str, country_code: str):
        """Log domain visit"""
        pool = await cls.get_pool()
        async with pool.acquire() as conn:
            await conn.execute('''
                INSERT INTO domain_visits (domain_id, ip_address, country_code)
                VALUES ($1, $2, $3)
            ''', domain_id, ip_address, country_code)

    @classmethod
    async def save_account(cls, email: str, password: str, domain_name: str):
        """Save account credentials"""
        pool = await cls.get_pool()
        async with pool.acquire() as conn:
            await conn.execute('''
                INSERT INTO accounts (email, password, domain_name)
                VALUES ($1, $2, $3)
                ON CONFLICT DO NOTHING
            ''', email, password, domain_name)

    @classmethod
    async def get_domain_stats(cls, domain_id: int, start_date: datetime = None, end_date: datetime = None):
        """Get domain statistics"""
        pool = await cls.get_pool()
        async with pool.acquire() as conn:
            query = '''
                SELECT 
                    COUNT(DISTINCT dv.ip_address) as visits,
                    COUNT(DISTINCT a.id) as registrations,
                    COUNT(DISTINCT dv.country_code) as countries
                FROM domains d
                LEFT JOIN domain_visits dv ON d.id = dv.domain_id
                LEFT JOIN accounts a ON d.name = a.domain_name
                WHERE d.id = $1
            '''
            params = [domain_id]

            if start_date:
                query += ' AND dv.created_at >= $2'
                params.append(start_date)
            if end_date:
                query += ' AND dv.created_at <= $3'
                params.append(end_date)

            return await conn.fetchrow(query, *params)
