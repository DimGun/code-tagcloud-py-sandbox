import unittest

from pygments.lexers.python import PythonLexer

from draw_code_tag_cloud import name_cloud, type_cloud, behavior_cloud, all_cloud
from extract_code_tags import extract_code_tags


class ExtractPythonTagsTest(unittest.TestCase):
    lexer = PythonLexer()

    def test_extracts_python_class_all(self):
        # given
        source_code = """
        class AuthorId:
            def __init__(self, raw_value: str):
                self.raw_value = raw_value
        """
        # when
        result = extract_code_tags(self.lexer, all_cloud(), set(), source_code)
        # then
        self.assertEqual(["AuthorId", "Raw_value", "Raw_value", "Raw_value"], result)

    def test_extracts_python_class_names(self):
        # given
        source_code = """
        class AuthorId:
            def __init__(self, raw_value: str):
                self.raw_value = raw_value
        """
        # when
        result = extract_code_tags(self.lexer, name_cloud(), set(), source_code)
        # then
        self.assertEqual(["Raw_value", "Raw_value", "Raw_value"], result)

    def test_extracts_python_class_types(self):
        # given
        source_code = """
        class AuthorId:
            def __init__(self, raw_value: str):
                self.raw_value = raw_value
        """
        # when
        result = extract_code_tags(self.lexer, type_cloud(), set(), source_code)
        # then
        self.assertEqual(["AuthorId"], result)

    def test_extracts_python_class_behavior(self):
        # given
        source_code = """
        class Author:
            def __init__(self, id: AuthorId, name: str):
                self.id = id
                self.name = name

            def greet(self, other: str) -> str:
                return f"Hi {other} I'm {self.name}"
        """
        # when
        result = extract_code_tags(self.lexer, behavior_cloud(), set(), source_code)
        # then
        self.assertEqual(["Greet"], result)

    def test_extracts_python_dataclass(self):
        # given
        source_code = """
        from dataclasses import dataclass

        @dataclass
        class Author:
            id: AuthorId
            name: str

            def greet(self, other: str) -> str:
                return f"Hi {other} I'm {self.name}"
        """
        # when
        result = extract_code_tags(self.lexer, type_cloud(), set(), source_code)
        # then
        self.assertEqual(["Author"], result)