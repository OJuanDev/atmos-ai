from app.core.config import settings


def main() -> None:
    print(f"Starting {settings.app_name}")
    print(f"Version: {settings.app_version}")
    print(f"Environment: {settings.environment}")
    print(f"Debug mode: {settings.debug}")


if __name__ == "__main__":
    main()
