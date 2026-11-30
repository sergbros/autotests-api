from enum import Enum


class APIRoutes(str, Enum):
    USERS = "/api/v1/users"
    FILES = "/api/v1/files"
    COURSES = "/api/v1/courses2"
    EXERCISES = "/api/v1/exercises"
    AUTHENTICATION = "/api/v1/authentication"

    def __str__(self):
        """
        добавлен специально, чтобы при преобразовании элементов Enum в строку (например,
        при конкатенации с другими строками или выводе в логах)
        возвращалась не сама переменная типа Enum, а именно её значение.
        :return:
        """
        return self.value
