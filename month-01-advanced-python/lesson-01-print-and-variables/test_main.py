# Проверка занятия 1. Запуск:  python -m unittest test_main
# Как устроены тесты, разберём позже — пока это просто кнопка «проверить себя».

import subprocess
import sys
import unittest
from pathlib import Path


class TestLesson01(unittest.TestCase):
    def run_main(self):
        here = Path(__file__).parent
        result = subprocess.run(
            [sys.executable, str(here / "main.py")],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        return result

    def test_program_runs_without_errors(self):
        result = self.run_main()
        self.assertEqual(result.returncode, 0, msg=result.stderr)

    def test_output_has_at_least_four_lines(self):
        result = self.run_main()
        lines = [line for line in result.stdout.splitlines() if line.strip()]
        self.assertGreaterEqual(
            len(lines), 4,
            msg="Ожидается минимум 4 непустые строки вывода. "
                "Выполни шаги 2-4 из урока.",
        )

    def test_no_todo_in_output(self):
        result = self.run_main()
        self.assertNotIn("TODO", result.stdout)


if __name__ == "__main__":
    unittest.main()
