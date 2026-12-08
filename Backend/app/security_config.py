"""Fail-closed runtime security configuration for ComplianceIQ."""
from urllib.parse import urlsplit


DEFAULT_CORS_ORIGINS = (
    "http://localhost:5173",
    "http://localhost:3000",
    "https://complianceiq.vercel.app",
    "https://repo-review-hazel.vercel.app",
)


def validate_secret_key(secret_key: str | None, environment: str = "development") -> str:
    """Require a strong, explicitly configured signing key in production."""
    key = secret_key or "CHANGE-THIS-IN-PRODUCTION"
    if environment.lower() == "production":
        if not secret_key or key == "CHANGE-THIS-IN-PRODUCTION" or len(key.encode("utf-8")) < 32:
            raise RuntimeError("Production SECRET_KEY must be configured and contain at least 32 UTF-8 bytes.")
    return key


def validate_demo_user_configuration(env) -> None:
    """Demo credentials are opt-in, unique, strong enough, and never production-safe."""
    production = env.get("ENVIRONMENT", "development").lower() == "production"
    enabled = env.get("CREATE_DEMO_USERS", "false").lower() == "true"
    if production and enabled:
        raise RuntimeError("CREATE_DEMO_USERS must be disabled in production.")
    if not enabled:
        return
    passwords = [
        env.get("DEMO_ADMIN_PASSWORD", ""),
        env.get("DEMO_OFFICER_PASSWORD", ""),
        env.get("DEMO_ANALYST_PASSWORD", ""),
    ]
    if any(len(password) < 12 for password in passwords):
        raise RuntimeError("All three DEMO_*_PASSWORD values must contain at least 12 characters.")
    if any(len(password.encode("utf-8")) > 72 for password in passwords):
        raise RuntimeError("Demo passwords must not exceed bcrypt's 72-byte UTF-8 limit.")
    if len(set(passwords)) != 3:
        raise RuntimeError("Each demo role must use a different password.")


def get_cors_origins(env) -> list[str]:
    """Return exact CORS origins and reject unsafe production configuration."""
    production = env.get("ENVIRONMENT", "development").lower() == "production"
    configured = env.get("CORS_ORIGINS")
    if production and not configured:
        raise RuntimeError("Set CORS_ORIGINS to exact deployed frontend origins in production.")
    origins = [
        origin.strip().rstrip("/")
        for origin in (configured.split(",") if configured else DEFAULT_CORS_ORIGINS)
        if origin.strip()
    ]
    if not origins:
        raise RuntimeError("At least one CORS origin must be configured.")
    if production:
        for origin in origins:
            try:
                parsed = urlsplit(origin)
                # Accessing .port validates that any supplied port is numeric
                # and within the legal TCP port range.
                port = parsed.port
            except ValueError as exc:
                raise RuntimeError(
                    "Production CORS_ORIGINS must contain valid exact HTTPS origins."
                ) from exc

            hostname = parsed.hostname or ""
            if (
                parsed.scheme != "https"
                or not parsed.netloc
                or not hostname
                or "*" in hostname
                or any(character.isspace() for character in hostname)
                or parsed.path
                or parsed.query
                or parsed.fragment
                or parsed.username
                or parsed.password
                or (port is not None and not 1 <= port <= 65535)
            ):
                raise RuntimeError(
                    "Production CORS_ORIGINS must contain exact HTTPS origins "
                    "with valid hosts and ports, without paths, credentials, "
                    "queries, fragments, or wildcards."
                )
    return origins
