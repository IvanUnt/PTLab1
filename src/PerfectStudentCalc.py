# -*- coding: utf-8 -*-
from Types import DataType


class PerfectStudentCalc:
    """Поиск студента со 100 баллами по всем дисциплинам.

    Индивидуальный вариант 3. Если подходящих студентов несколько, выводится
    первый найденный; если таких студентов нет — выводится сообщение об их
    отсутствии.
    """

    NO_PERFECT_STUDENT_MESSAGE = (
        'Нет студентов, имеющих 100 баллов по всем дисциплинам'
    )

    def __init__(self, data: DataType) -> None:
        self.data: DataType = data

    def calc(self) -> str | None:
        for student, subjects in self.data.items():
            if subjects and all(score == 100 for _, score in subjects):
                return student
        return None

    def result_message(self) -> str:
        student = self.calc()
        if student is None:
            return self.NO_PERFECT_STUDENT_MESSAGE
        return f'Студент со 100 баллами по всем дисциплинам: {student}'
