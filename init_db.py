import asyncio
import asyncpg
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

DB_CONFIG = {
    "user": "postgres",
    "password": "password",
    "database": "database",
    "host": "localhost",
    "port": 5432
}


async def init_database():
    """Initialize database tables for domain-based tracking"""
    try:
        conn = await asyncpg.connect(**DB_CONFIG)
        logger.info("Connected to database")

        # Create influencers table
        await conn.execute('''
            CREATE TABLE IF NOT EXISTS influencers (
                id SERIAL PRIMARY KEY,
                telegram_id BIGINT UNIQUE NOT NULL,
                username VARCHAR(255),
                created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
            );
        ''')
        logger.info("Created influencers table")

        # Create domains table
        await conn.execute('''
            CREATE TABLE IF NOT EXISTS domains (
                id SERIAL PRIMARY KEY,
                name VARCHAR(255) NOT NULL UNIQUE,
                influencer_id INTEGER REFERENCES influencers(id) ON DELETE CASCADE,
                status VARCHAR(20) DEFAULT 'pending',
                created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                is_active BOOLEAN DEFAULT true
            );
        ''')
        logger.info("Created domains table")

        # Create domain_visits table
        await conn.execute('''
            CREATE TABLE IF NOT EXISTS domain_visits (
                id SERIAL PRIMARY KEY,
                domain_id INTEGER REFERENCES domains(id) ON DELETE CASCADE,
                ip_address VARCHAR(45) NOT NULL,
                country_code VARCHAR(2),
                visit_time TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
            );
        ''')
        logger.info("Created domain_visits table")

        # Create registrations table
        await conn.execute('''
            CREATE TABLE IF NOT EXISTS registrations (
                id SERIAL PRIMARY KEY,
                email VARCHAR(255) NOT NULL,
                password VARCHAR(255) NOT NULL,
                domain_id INTEGER REFERENCES domains(id) ON DELETE CASCADE,
                ip_address VARCHAR(45) NOT NULL,
                country_code VARCHAR(2),
                status VARCHAR(20) DEFAULT 'active',
                created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
            );
        ''')
        logger.info("Created registrations table")

        # Create blocked_ips table
        await conn.execute('''
            CREATE TABLE IF NOT EXISTS blocked_ips (
                id SERIAL PRIMARY KEY,
                ip_address VARCHAR(45) NOT NULL UNIQUE,
                created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
            );
        ''')
        logger.info("Created blocked_ips table")

        await conn.close()
        logger.info("Database initialization completed successfully")

    except Exception as e:
        logger.error(f"Error initializing database: {e}")
        raise e

if __name__ == '__main__':
    asyncio.run(init_database())
