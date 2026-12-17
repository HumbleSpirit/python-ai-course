# Проверка занятия 4. Запуск:  python -m unittest test_main
# Как устроены тесты, разберём позже — пока это просто кнопка «проверить себя».
# Этот тест сам «печатает» ответы на вопросы программы: имя, возраст,
# цену, количество и город с пробелами по краям.

import subprocess
import sys
import unittest
from pathlib import Path


class TestLesson04(unittest.TestCase):
    def run_main(self):
        here = Path(__file__).parent
        answers = "Сергей\n42\n19.9\n3\n  зигбург  \n"
        result = subprocess.run(
            [sys.executable, str(here / "main.py")],
            input=answers,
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
            "Привет, Сергей!",
            "В следующем году тебе будет 43.",
            "Итого: 59.70 €",
            "Город: Зигбург",
        ]
        for line in expected:
            self.assertIn(
                line,
                result.stdout,
                msg=f"В выводе нет строки «{line}». "
                    "Проверь шаги 1-4 из урока: тест вводил имя Сергей, "
                    "возраст 42, цену 19.9, количество 3 и город с пробелами.",
            )


if __name__ == "__main__":
    unittest.main()
