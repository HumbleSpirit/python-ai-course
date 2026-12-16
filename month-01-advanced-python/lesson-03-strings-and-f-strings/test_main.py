# Проверка занятия 3. Запуск:  python -m unittest test_main
# Как устроены тесты, разберём позже — пока это просто кнопка «проверить себя».

import subprocess
import sys
import unittest
from pathlib import Path


class TestLesson03(unittest.TestCase):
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

    def test_expected_results_in_output(self):
        result = self.run_main()
        expected = [
            "Меня зовут Сергей, я живу в городе Зигбург.",
            "Занятие 3 из 130. Осталось: 127.",
            "Город: Зигбург",
            "Цена книги: 19.90 €",
        ]
        for line in expected:
            self.assertIn(
                line,
                result.stdout,
                msg=f"В выводе нет строки «{line}». "
                    "Проверь шаги 2-5 из урока.",
            )


if __name__ == "__main__":
    unittest.main()
