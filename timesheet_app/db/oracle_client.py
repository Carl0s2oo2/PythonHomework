import oracledb

print("Running in thin mode:", oracledb.is_thin_mode())


oracledb.defaults.fetch_lobs = False
oracledb.defaults.db_opentelemetry_enabled = False
oracledb.defaults.threaded = True


class OracleClient:
    """Async Oracle DB Client using connection pooling."""

    def __init__(self, user: str, password: str, dsn: str):
        self.user = user
        self.password = password
        self.dsn = dsn
        self.pool = None

    async def init_pool(self):
        print('Initializing Oracle connection pool...')
        """Initilize the Oracle connection pool."""
        self.pool = oracledb.create_pool_async(
            user=self.user,
            password=self.password,
            dsn=self.dsn,
            min=1,
            max=5,
            increment=1,
            mode=oracledb.SYSDBA
        )
        print('Oracle connection pool initialized.')

    async def fetch_all(self, query: str, params=None):
        """Execute a SELECT query asynchronously and return all rows."""
        print("Executing query:", query)
        async with self.pool.acquire() as connection:
            async with connection.cursor() as cursor:
                await cursor.execute(query, params or {})
                columns = [col[0].lower() for col in cursor.description]
                rows = await cursor.fetchall()
                return [dict(zip(columns, row)) for row in rows]

    async def close(self):
        """Close the Oracle connection pool."""
        if self.pool:
            await self.pool.close()
