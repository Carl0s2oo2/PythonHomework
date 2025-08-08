import asyncio
from db.oracle_client import OracleClient
from models.timesheet import Employee
from workers.processor import EmployeeProcessor
import json
from typing import List


async def test_query():
    client = OracleClient(
        user='sys',
        password='ParolaOracle123',
        dsn='localhost:1521/xepdb1'
    )
    await client.init_pool()
    raw_rows = await client.fetch_all("SELECT * FROM employees")

    employees = [Employee(**row) for row in raw_rows]

    queue = asyncio.Queue()
    worker = EmployeeProcessor(queue)

    worker_task = asyncio.create_task(worker.run())

    for e in employees:
        await queue.put(e)

    await queue.put(None)

    await queue.join()
    await worker_task
    await client.close()


async def fetch_and_process_employees(status: str = None, export: str = None):
    client = OracleClient(
        user='sys',
        password='ParolaOracle123',
        dsn='localhost:1521/xepdb1'
    )
    await client.init_pool()

    query = "SELECT * FROM employees"
    params = {}

    if status:
        query += " WHERE status = :status"
        params['status'] = status

    rows = await client.fetch_all(query, params)
    employees = [Employee(**row) for row in rows]

    queue = asyncio.Queue()
    worker = EmployeeProcessor(queue)
    worker_task = asyncio.create_task(worker.run())

    for e in employees:
        await queue.put(e)

    await queue.put(None)
    await queue.join()
    await worker_task
    await client.close()

    if export:
        export_employees_to_json(employees, export)


def export_employees_to_json(employees: List[Employee], output_path: str) -> None:
    """Export employee data to a JSON file."""
    with open(output_path, 'w', encoding='utf-8') as f:
        data = [emp.model_dump(mode="json") for emp in employees]
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Exported {len(employees)} employees to {output_path}")
