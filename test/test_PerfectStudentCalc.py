# -*- coding: utf-8 -*-
import pytest

from src.PerfectStudentCalc import PerfectStudentCalc
from src.Types import DataType


class TestPerfectStudentCalc:

    @pytest.fixture()
    def data_with_perfect(self) -> DataType:
        return {
            "Иванов Иван Иванович": [
                ("математика", 100), ("литература", 100)
            ],
            "Петров Петр Петрович": [
                ("математика", 90), ("литература", 100)
            ]
        }

    def test_init(self, data_with_perfect: DataType) -> None:
        calc = PerfectStudentCalc(data_with_perfect)
        assert calc.data == data_with_perfect

    def test_find_perfect_student(self, data_with_perfect: DataType) -> None:
        assert PerfectStudentCalc(data_with_perfect).calc() == \
            "Иванов Иван Иванович"

    def test_no_perfect_student(self) -> None:
        data: DataType = {"Иванов Иван Иванович": [("математика", 99)]}
        assert PerfectStudentCalc(data).calc() is None

    def test_result_message_without_perfect_student(self) -> None:
        data: DataType = {"Иванов Иван Иванович": [("математика", 99)]}
        message = PerfectStudentCalc(data).result_message()
        assert message == PerfectStudentCalc.NO_PERFECT_STUDENT_MESSAGE

    def test_result_message_with_perfect_student(
            self, data_with_perfect: DataType) -> None:
        message = PerfectStudentCalc(data_with_perfect).result_message()
        assert "Иванов Иван Иванович" in message

    def test_multiple_perfect_students_returns_first(self) -> None:
        data: DataType = {
            "Иванов Иван Иванович": [("математика", 100)],
            "Петров Петр Петрович": [("математика", 100)]
        }
        assert PerfectStudentCalc(data).calc() == "Иванов Иван Иванович"

    def test_empty_subjects_are_not_perfect(self) -> None:
        data: DataType = {"Иванов Иван Иванович": []}
        assert PerfectStudentCalc(data).calc() is None

    def test_empty_data(self) -> None:
        assert PerfectStudentCalc({}).calc() is None
