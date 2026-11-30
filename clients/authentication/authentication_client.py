import allure
from httpx import Response

from clients.api_client import APIClient
from clients.api_coverage import tracker

from clients.public_http_builder import get_public_http_client
from clients.authentication.authentication_schema import LoginRequestSchema, RefreshRequestSchema, LoginResponseSchema
from tools.routes import APIRoutes


# Старые модели с использованием TypedDict были удалены
class AuthenticationClient(APIClient):
    """
    Клиент для работы с /api/v1/authentication
    """

    # Теперь используем pydantic-модель для аннотации
    @allure.step("Authenticate user")
    # Добавили сбор покрытия для эндпоинта POST /api/v1/authentication/login
    @tracker.track_coverage_httpx(f"{APIRoutes.AUTHENTICATION}/login")
    def login_api(self, request: LoginRequestSchema) -> Response:
        """
        Метод выполняет аутентификацию пользователя.

        :param request: Словарь с email и password.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post(
            # Вместо /api/v1/authentication используем APIRoutes.AUTHENTICATION
            # url="/api/v1/authentication/login",
            f"{APIRoutes.AUTHENTICATION}/login",
            json=request.model_dump(by_alias=True)
        )

    # Теперь используем pydantic-модель для аннотации
    @allure.step("Refresh authentication token")
    # Добавили сбор покрытия для эндпоинта POST /api/v1/authentication/refresh
    @tracker.track_coverage_httpx(f"{APIRoutes.AUTHENTICATION}/refresh")
    def refresh_api(self, request: RefreshRequestSchema) -> Response:
        """
        Метод обновляет токен авторизации.

        :param request: Словарь с refreshToken.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post(
            # Вместо /api/v1/authentication используем APIRoutes.AUTHENTICATION
            # url="/api/v1/authentication/refresh",
            f"{APIRoutes.AUTHENTICATION}/refresh",
            json=request.model_dump(by_alias=True)
        )

    # Добавили метод login
    # Теперь используем pydantic-модель для аннотации
    def login(self, request: LoginRequestSchema) -> LoginResponseSchema:
        response = self.login_api(request)  # Отправляем запрос на аутентификацию
        #return response.json()  # Извлекаем JSON из ответа
        return LoginResponseSchema.model_validate_json(response.text)


# Добавляем builder для AuthenticationClient
def get_authentication_client() -> AuthenticationClient:
    """
    Функция создаёт экземпляр AuthenticationClient с уже настроенным HTTP-клиентом.

    :return: Готовый к использованию AuthenticationClient.
    """
    return AuthenticationClient(client=get_public_http_client())
