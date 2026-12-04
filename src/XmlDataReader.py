# -*- coding: utf-8 -*-
import xml.etree.ElementTree as ET

from DataReader import DataReader
from Types import DataType


class XmlDataReader(DataReader):
    """Чтение данных о студентах из файлов формата XML.

    Формат файла (индивидуальный вариант 3). Имя студента хранится в атрибуте
    ``name`` элемента ``student``, дисциплины — во вложенных элементах
    ``subject`` с атрибутами ``name`` и ``score`` (полное имя студента
    содержит пробелы, поэтому не может быть именем тега):

    .. code-block:: xml

        <?xml version="1.0" encoding="UTF-8" ?>
        <students>
          <student name="Иванов Иван Иванович">
            <subject name="математика" score="67"/>
            <subject name="литература" score="100"/>
          </student>
        </students>
    """

    def read(self, path: str) -> DataType:
        students: DataType = {}
        root = ET.parse(path).getroot()
        for student in root.findall("student"):
            name = student.get("name")
            subjects: list[tuple[str, int]] = []
            for subject in student.findall("subject"):
                subjects.append((subject.get("name"),
                                 int(subject.get("score"))))
            students[name] = subjects
        return students
