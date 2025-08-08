import asyncio
from models.timesheet import Employee


class EmployeeProcessor:
    def __init__(self, queue: asyncio.Queue):
        self.queue = queue

    async def run(self):
        """Continuously consume employee records from the queue."""
        while True:
            employee = await self.queue.get()

            if employee is None:
                self.queue.task_done()
                break

            await self.process_employee(employee)
            self.queue.task_done()

    async def process_employee(self, employee: Employee):
        """Simulated async processing."""
        await asyncio.sleep(1)
        print(f"Processed: {employee.emp_name} {employee.email}")
