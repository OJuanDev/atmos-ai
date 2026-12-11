from app.core.config import settings


def main() -> None:
    print(f"Starting {settings.app_name}")
    print(f"Version: {settings.app_version}")
    print(f"Environment: {settings.environment}")
    print(f"Debug mode: {settings.debug}")
    print(f"Weather API URL: {settings.weather_api_url}")
    print(f"Request TimeOut: {settings.request_timeout}")
    print(f"Default city: {settings.default_city}")


if __name__ == "__main__":
    main()
