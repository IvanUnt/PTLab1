# -*- coding: utf-8 -*-
import pytest

from src.Types import DataType
from src.XmlDataReader import XmlDataReader


class TestXmlDataReader:

    @pytest.fixture()
    def file_and_data_content(self) -> tuple[str, DataType]:
        text = (
            '<?xml version="1.0" encoding="UTF-8" ?>\n'
            '<students>\n'
            '  <student name="Иванов Константин Дмитриевич">\n'
            '    <subject name="математика" score="91"/>\n'
            '    <subject name="химия" score="100"/>\n'
            '  </student>\n'
            '  <student name="Петров Петр Семенович">\n'
            '    <subject name="русский язык" score="87"/>\n'
            '    <subject name="литература" score="78"/>\n'
            '  </student>\n'
            '</students>'
        )

        data = {
            "Иванов Константин Дмитриевич": [
                ("математика", 91), ("химия", 100)
            ],
            "Петров Петр Семенович": [
                ("русский язык", 87), ("литература", 78)
            ]
        }
        return text, data

    @pytest.fixture()
    def filepath_and_data(self,
                          file_and_data_content: tuple[str, DataType],
                          tmp_path) -> tuple[str, DataType]:
        p = tmp_path / "my_data.xml"
        p.write_text(file_and_data_content[0], encoding='utf-8')
        return str(p), file_and_data_content[1]

    def test_read(self, filepath_and_data: tuple[str, DataType]) -> None:
        file_content = XmlDataReader().read(filepath_and_data[0])
        assert file_content == filepath_and_data[1]

    def test_scores_are_integers(
            self, filepath_and_data: tuple[str, DataType]) -> None:
        content = XmlDataReader().read(filepath_and_data[0])
        for subjects in content.values():
            for _, score in subjects:
                assert isinstance(score, int)
