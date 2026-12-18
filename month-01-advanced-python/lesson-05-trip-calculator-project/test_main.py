# Проверка занятия 5. Запуск:  python -m unittest test_main
# Как устроены тесты, разберём позже — пока это просто кнопка «проверить себя».
# Этот тест сам «печатает» ответы на вопросы программы: город с пробелами,
# расстояние 120 км, расход 7.5 л/100 км, цену 1.8 евро и 4 человек.

import subprocess
import sys
import unittest
from pathlib import Path


class TestLesson05(unittest.TestCase):
    def run_main(self):
        here = Path(__file__).parent
        answers = "  кёльн  \n120\n7.5\n1.8\n4\n"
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
            "=== Калькулятор поездки ===",
            "Город назначения: Кёльн",
            "Расстояние: 120.0 км",
            "Нужно топлива: 9.00 л",
            "Стоимость топлива: 16.20 €",
            "На одного человека: 4.05 €",
        ]
        for line in expected:
            self.assertIn(
                line,
                result.stdout,
                msg=f"В выводе нет строки «{line}». "
                    "Проверь шаги 1-5 из урока: тест вводил город с пробелами, "
                    "120 км, расход 7.5, цену 1.8 и 4 человек.",
            )


if __name__ == "__main__":
    unittest.main()
