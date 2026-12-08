# ============================================================
# FILE: backend/app/main.py
# ============================================================
#
# WHAT IS THIS FILE?
# ------------------
# This is the ENTRY POINT of your entire backend.
# When you start the server, this file runs first.
#
# Think of this file as the "receptionist" of your application.
# Every request from the frontend comes here first.
# This file decides what to do with each request.
#
# This file handles:
#   1. Starting the server and creating the database tables
#   2. Optional, explicitly configured demo-user provisioning
#   3. The login system (checking password, issuing a token)
#   4. All the API routes (what happens when the frontend calls each URL)
#
# HOW TO START THE SERVER:
# ------------------------
# Open your terminal, go to the backend/ folder, and type:
#     uvicorn app.main:app --reload
#
# Then open this URL in your browser:
#     http://localhost:8000/docs
#
# You will see a beautiful interactive page where you can test
# every single API endpoint by clicking buttons.
# The --reload flag means the server automatically restarts
# when you save any file. You don't need to restart manually.
#
# Demo users are disabled by default. For local demos only, opt in with
# CREATE_DEMO_USERS=true and provide unique DEMO_*_PASSWORD values.
# ============================================================

import os
import json
from contextlib import asynccontextmanager
from datetime import datetime, timedelta
from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Request, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel, Field, field_validator
import re
from sqlalchemy.orm import Session
import logging
from ml.pipeline import analyze_transaction
from app.database import (
    Alert, AuditLog, Base, Transaction, User, engine, get_db
)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)


def validate_demo_user_configuration() -> None:
    """Validate opt-in demo credentials and prohibit them in production."""
    is_production = os.getenv("ENVIRONMENT", "development").lower() == "production"
    demo_enabled = os.getenv("CREATE_DEMO_USERS", "false").lower() == "true"
    if is_production and demo_enabled:
        raise RuntimeError("CREATE_DEMO_USERS must be disabled in production.")
    if not demo_enabled:
        return

    passwords = [
        os.getenv("DEMO_ADMIN_PASSWORD", ""),
        os.getenv("DEMO_OFFICER_PASSWORD", ""),
        os.getenv("DEMO_ANALYST_PASSWORD", ""),
    ]
    if any(len(password) < 12 for password in passwords):
        raise RuntimeError(
            "All three DEMO_*_PASSWORD values must contain at least 12 characters."
        )
    if any(len(password.encode("utf-8")) > 72 for password in passwords):
        raise RuntimeError(
            "Demo passwords must not exceed bcrypt's 72-byte UTF-8 limit."
        )
    if len(set(passwords)) != len(passwords):
        raise RuntimeError("Each demo role must use a different password.")


def safe_json(obj):
    import numpy as np
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, (np.integer, np.floating)):
        return obj.item()
    return obj
load_dotenv()

# â”€â”€ SECURITY SETUP â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# SECRET_KEY: a long random string used to sign JWT tokens.
# Anyone with this string can create fake tokens, so NEVER share it.
# We load it from the .env file.
SECRET_KEY = os.getenv("SECRET_KEY", "CHANGE-THIS-IN-PRODUCTION")
if os.getenv("ENVIRONMENT", "development").lower() == "production" and (
    not os.getenv("SECRET_KEY")
    or SECRET_KEY == "CHANGE-THIS-IN-PRODUCTION"
    or len(SECRET_KEY.encode("utf-8")) < 32
):
    raise RuntimeError(
        "A production SECRET_KEY must be configured and contain at least 32 UTF-8 bytes."
    )
ALGORITHM = "HS256"
TOKEN_EXPIRE_HOURS = 8

# pwd_context: handles bcrypt password hashing.
# bcrypt is a one-way scrambler. Given "password123", it produces
# "$2b$12$abc...xyz" â€” a string that looks like garbage.
# You can check if "password123" matches the garbage, but you
# cannot reverse the garbage to find "password123".
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# oauth2_scheme: tells FastAPI where to look for the JWT token in requests.
# The frontend sends it as a header: "Authorization: Bearer <token>"
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")



# â”€â”€ HELPER FUNCTIONS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

def hash_password(plain_password: str) -> str:
    """Convert a plain password into a bcrypt hash for safe storage."""
    if len(plain_password.encode("utf-8")) > 72:
        raise ValueError("Password must be no more than 72 UTF-8 bytes for bcrypt.")
    return pwd_context.hash(plain_password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Check if a plain password matches a stored hash.
    Returns True if they match, False otherwise.
    Called during login to verify the entered password.
    """
    return pwd_context.verify(plain_password, hashed_password)


def password_fits_bcrypt(plain_password: str) -> bool:
    """Return whether a password fits bcrypt's 72-byte UTF-8 input limit."""
    return len(plain_password.encode("utf-8")) <= 72


def create_access_token(user_id: str, email: str, role: str) -> str:
    """
    Create a JWT token â€” a signed "ID badge" valid for 8 hours.

    The token contains: user_id, email, role, expiry time.
    It is signed with SECRET_KEY so it cannot be tampered with.
    Anyone with this token can act as this user until it expires.

    Think of it like a concert wristband:
    - It proves you paid (logged in legitimately)
    - It expires at midnight (8 hours)
    - If someone forges it, security (our server) catches it
    """
    payload = {
        "sub": user_id,       # "sub" = subject (who this token is for)
        "email": email,
        "role": role,
        "exp": datetime.utcnow() + timedelta(hours=TOKEN_EXPIRE_HOURS),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
) -> User:
    """
    FastAPI "dependency" â€” reads the JWT token from the request
    and returns the logged-in user.

    Add this to any route that requires login:
        current_user: User = Depends(get_current_user)

    FastAPI calls this automatically before running your route.
    If the token is missing or invalid, it blocks the request with a 401 error.
    """
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("sub")
        if not isinstance(user_id, str) or not user_id.strip():
            raise HTTPException(
                status_code=401,
                detail="Token is invalid or has expired. Please log in again.",
            )
    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Token is invalid or has expired. Please log in again.",
        )

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=401, detail="User not found.")
    if not user.is_active:
        raise HTTPException(status_code=403, detail="Account is deactivated.")
    return user


def require_roles(allowed_roles: list):
    """
    FastAPI "dependency factory" â€” blocks a route if the user's
    role is not in the allowed list.

    HOW TO USE:
        @app.put("/alerts/{id}/resolve")
        def resolve(
            id: str,
            current_user: User = Depends(require_roles(["officer","admin"]))
        ):
            ...

    If an analyst tries to hit this route, they get:
        403 Forbidden: "Access denied. Required roles: [officer, admin]"

    IMPORTANT: This check happens on the SERVER â€” not just in the UI.
    Hiding buttons in the frontend is cosmetic only. The real
    enforcement is here, on every API call.
    """
    def checker(current_user: User = Depends(get_current_user)):
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail=f"Access denied. Required: {allowed_roles}. Your role: {current_user.role}",
            )
        return current_user
    return checker


def write_audit_log(
    db: Session,
    action: str,
    detail: str,
    user_id: str = None,
    ip: str = None,
):
    """
    Write one row to the audit_logs table.
    Call this in any route where you want to record what happened.

    Example:
        write_audit_log(db, "alert_resolved", "Alert abc123 resolved", user_id=current_user.id)
    """
    log = AuditLog(
        user_id=user_id,
        action=action,
        detail=detail,
        ip_address=ip,
    )
    db.add(log)


# â”€â”€ REQUEST / RESPONSE SCHEMAS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Pydantic models define the shape of JSON data your API accepts and returns.
# FastAPI validates all incoming data against these automatically.
# If the data doesn't match, FastAPI returns a 422 error automatically.

class LoginRequest(BaseModel):
    email: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: str
    email: str
    role: str

class CreateUserRequest(BaseModel):
    email: str = Field(min_length=5, max_length=254)
    password: str = Field(min_length=12, max_length=72)
    role: str = "analyst"

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        value = value.strip().lower()
        if not re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", value):
            raise ValueError("A valid email address is required.")
        return value

    @field_validator("password")
    @classmethod
    def validate_password_bytes(cls, value: str) -> str:
        if len(value.encode("utf-8")) > 72:
            raise ValueError("Password must be no more than 72 UTF-8 bytes.")
        return value

    @field_validator("role")
    @classmethod
    def validate_role(cls, value: str) -> str:
        if value not in {"analyst", "officer", "admin"}:
            raise ValueError("Role must be analyst, officer, or admin.")
        return value

class AlertResolveRequest(BaseModel):
    notes: str = Field(default="", max_length=2000)

class TransactionCheckRequest(BaseModel):
    """What you send when submitting a transaction for checking."""
    sender_account: str = Field(min_length=1, max_length=128)
    receiver_account: str = Field(min_length=1, max_length=128)
    amount: float = Field(gt=0, le=1_000_000_000_000, allow_inf_nan=False)
    transaction_type: str = Field(default="transfer", pattern="^(transfer|payment|withdrawal|deposit)$")
    hour_of_day: int = Field(default=12, ge=0, le=23)
    tx_count_7d: int = Field(default=1, ge=0, le=100_000)
    kyc_verified: bool

    @field_validator("sender_account", "receiver_account")
    @classmethod
    def validate_account_identifiers(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Account identifier cannot be blank.")
        return value

class ChatbotRequest(BaseModel):
    question: str = Field(min_length=3, max_length=4000)

    @field_validator("question")
    @classmethod
    def validate_question_not_blank(cls, value: str) -> str:
        value = value.strip()
        if len(value) < 3:
            raise ValueError("Question must contain at least 3 non-whitespace characters.")
        return value


# â”€â”€ APP STARTUP â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Code inside @asynccontextmanager runs ONCE when the server starts.
# Use it for one-time setup: creating tables and optional demo accounts.
@asynccontextmanager
async def lifespan(app: FastAPI):
    validate_demo_user_configuration()
    logger.info("ComplianceIQ starting up...")

    # Create all database tables if they don't exist yet.
    # This is safe to run every time â€” if tables exist, it does nothing.
    Base.metadata.create_all(bind=engine)
    logger.info("  Database tables ready.")

    # Demo accounts are opt-in and must never be created implicitly.
    db = next(get_db())
    try:
        if os.getenv("CREATE_DEMO_USERS", "false").lower() == "true":
            demo_users = [
                ("admin@complianceiq.com", "admin"),
                ("officer@complianceiq.com", "officer"),
                ("analyst@complianceiq.com", "analyst"),
            ]
            for email, role in demo_users:
                if not db.query(User).filter(User.email == email).first():
                    password = os.getenv(f"DEMO_{role.upper()}_PASSWORD")
                    if not password or len(password) < 12:
                        raise RuntimeError(
                            f"Set DEMO_{role.upper()}_PASSWORD (at least 12 characters) "
                            "when CREATE_DEMO_USERS=true."
                        )
                    db.add(User(email=email, hashed_password=hash_password(password), role=role))
            db.commit()
            logger.warning("Opt-in demo users configured; disable CREATE_DEMO_USERS after setup.")
        else:
            logger.info("Demo account creation disabled.")
    finally:
        db.close()

    logger.info("  Ready. Visit: http://localhost:8000/docs")
    yield  # Server runs here. Everything above = startup. Below = shutdown.
    logger.info("ComplianceIQ shutting down.")


# â”€â”€ CREATE THE APP â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
app = FastAPI(
    title="ComplianceIQ API",
    description="AI-powered compliance monitoring for Indian fintech.",
    version="1.0.0",
    lifespan=lifespan,
)

# â”€â”€ CORS CONFIGURATION â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# CORS = Cross-Origin Resource Sharing.
# Without this, your React frontend (on port 5173) CANNOT call this server
# (on port 8000). Browsers block it as a security measure.
# This tells the browser: "yes, requests from these origins are allowed."
# Comma-separated exact origins. Keep localhost defaults for development;
# production deployments should set CORS_ORIGINS to their deployed frontend(s).
_DEFAULT_CORS_ORIGINS = (
    "http://localhost:5173,"
    "http://localhost:3000,"
    "https://complianceiq.vercel.app,"
    "https://repo-review-hazel.vercel.app"
)
_configured_cors_origins = os.getenv("CORS_ORIGINS")
_configured_origin_list = [
    origin.strip().rstrip("/")
    for origin in (_configured_cors_origins or _DEFAULT_CORS_ORIGINS).split(",")
    if origin.strip()
]
if os.getenv("ENVIRONMENT", "development").lower() == "production":
    if not _configured_cors_origins or not _configured_cors_origins.strip():
        raise RuntimeError(
            "Set CORS_ORIGINS to the exact deployed frontend origin(s) in production."
        )
    if "*" in _configured_origin_list:
        raise RuntimeError(
            "CORS_ORIGINS must not contain a wildcard when credentials are enabled."
        )
    if any(
        not origin.startswith("https://")
        or "://" not in origin
        or "/" in origin.split("://", 1)[1]
        for origin in _configured_origin_list
    ):
        raise RuntimeError(
            "Production CORS_ORIGINS entries must be exact HTTPS origins without paths."
        )

CORS_ORIGINS = _configured_origin_list

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "Accept"],
)


# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
# API ROUTES
# Each function below handles one type of request from the frontend.
# The decorator (@app.get, @app.post, etc.) says:
#   - Which HTTP method (GET = read data, POST = send data, PUT = update)
#   - Which URL path ("/auth/login", "/alerts", etc.)
# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•


# â”€â”€ HEALTH CHECK â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@app.get("/", tags=["health"])
def root():
    """
    Health check endpoint.
    Railway and Vercel use this to check if your service is alive.
    Returns a simple JSON response confirming the server is running.
    """
    return {
        "status": "running",
        "app": "ComplianceIQ",
        "version": "1.0.0",
        "docs": "/docs",
    }

@app.get("/ml/health", tags=["health"])
def ml_health():
    """
    Checks whether the ML pipeline is available and the model can be loaded.
    """
    try:
        sample_transaction = {
            "sender_account": "TEST001",
            "receiver_account": "TEST002",
            "amount": 1000,
            "hour_of_day": 12,
            "tx_count_7d": 1,
            "kyc_verified": True,
        }

        result = analyze_transaction(sample_transaction)
        required = {
            "risk_level",
            "ml_probability",
            "flagged",
            "rule_violations",
            "shap_explanation",
            "summary",
        }
        if not isinstance(result, dict) or not required.issubset(result):
            raise RuntimeError("ML pipeline returned an incomplete response.")
        probability = result["ml_probability"]
        if (
            result["risk_level"] not in {"HIGH", "MEDIUM", "LOW"}
            or isinstance(probability, bool)
            or not isinstance(probability, (int, float))
            or not 0 <= probability <= 1
            or not isinstance(result["flagged"], bool)
            or not isinstance(result["rule_violations"], list)
            or not all(isinstance(item, dict) for item in result["rule_violations"])
            or not isinstance(result["shap_explanation"], list)
            or not all(isinstance(item, dict) for item in result["shap_explanation"])
            or not isinstance(result["summary"], str)
        ):
            raise RuntimeError("ML pipeline returned an invalid response.")
        expected_flagged = (
            result["risk_level"] in {"HIGH", "MEDIUM"}
            or bool(result["rule_violations"])
        )
        if result["flagged"] != expected_flagged:
            raise RuntimeError("ML pipeline returned an inconsistent flag.")
        return {
            "status": "healthy",
            "pipeline": "local inference available",
            "model_response": "valid",
        }

        

    except Exception as e:
        logger.exception("ML health check failed")
        raise HTTPException(
            status_code=503,
            detail="ML pipeline is unavailable.",
        )


# â”€â”€ LOGIN â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
def commit_login_event(db: Session) -> None:
    """Commit login counters and audit records as one recoverable transaction."""
    try:
        db.commit()
    except Exception as exc:
        db.rollback()
        logger.exception("Login state and audit event could not be committed")
        raise HTTPException(
            status_code=503,
            detail="Login could not be completed because the database is unavailable.",
        ) from exc


@app.post("/auth/login", response_model=LoginResponse, tags=["auth"])
#def login(request: LoginRequest, req: Request, db: Session = Depends(get_db)):
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    req: Request = None,
    db: Session = Depends(get_db)
):
    """
    Login endpoint.

    What happens step by step:
    1. Find the user by their email in the database
    2. Check if their account is locked (too many wrong passwords)
    3. Verify their password against the stored bcrypt hash
    4. If correct: issue a JWT token valid for 8 hours
    5. Write a "login_success" event to the audit log

    Try it in /docs:
        POST /auth/login
        Use OAuth2 form fields: username=<provisioned email>, password=<password>.
        Demo users exist only when explicitly provisioned with CREATE_DEMO_USERS=true.
    """
    ip = req.client.host

    # Step 1: Find user by email
    user = db.query(User).filter(User.email == form_data.username.strip().lower()).first()
    if not user:
        # Record unknown-account attempts without revealing account existence.
        write_audit_log(
            db,
            "login_failed",
            "Failed login for unknown account",
            user_id=None,
            ip=ip,
        )
        commit_login_event(db)
        raise HTTPException(status_code=401, detail="Invalid email or password.")

    # Step 2: Check if account is active
    if not user.is_active:
        raise HTTPException(
            status_code=403,
            detail="This account has been deactivated. Contact your admin.",
        )

    # Step 3: Check if account is temporarily locked
    if user.locked_until and user.locked_until > datetime.utcnow():
        mins = int((user.locked_until - datetime.utcnow()).total_seconds() / 60) + 1
        raise HTTPException(
            status_code=429,
            detail=f"Account locked. Try again in {mins} minute(s).",
        )

    # Step 4: Verify password. bcrypt accepts at most 72 UTF-8 bytes.
    # Treat oversized input as a failed login instead of passing it to bcrypt.
    password_matches = (
        password_fits_bcrypt(form_data.password)
        and verify_password(form_data.password, user.hashed_password)
    )
    if not password_matches:
        user.failed_login_count += 1
        if user.failed_login_count >= 5:
            # Lock the account for 15 minutes
            user.locked_until = datetime.utcnow() + timedelta(minutes=15)
            user.failed_login_count = 0
            write_audit_log(
                db,
                "login_locked",
                "Account locked for 15 minutes after repeated failed login attempts",
                user_id=user.id,
                ip=ip,
            )
            commit_login_event(db)
            raise HTTPException(
                status_code=429,
                detail="Account locked for 15 minutes after 5 failed attempts.",
            )
        write_audit_log(db, "login_failed", f"Failed attempt {user.failed_login_count}/5", user_id=user.id, ip=ip)
        commit_login_event(db)
        raise HTTPException(status_code=401, detail="Invalid email or password.")

    # Step 5: Login successful!
    user.failed_login_count = 0
    user.locked_until = None
    user.last_login_at = datetime.utcnow()
    token = create_access_token(user.id, user.email, user.role)
    write_audit_log(db, "login_success", f"Successful login from {ip}", user_id=user.id, ip=ip)
    commit_login_event(db)

    return LoginResponse(
        access_token=token,
        user_id=user.id,
        email=user.email,
        role=user.role,
    )


# â”€â”€ GET MY PROFILE â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@app.get("/auth/me", tags=["auth"])
def get_my_profile(current_user: User = Depends(get_current_user)):
    """
    Returns the currently logged-in user's profile.
    The frontend calls this on page load to know who is logged in.

    Requires: a valid JWT token in the Authorization header.
    """
    return {
        "id": current_user.id,
        "email": current_user.email,
        "role": current_user.role,
        "last_login_at": current_user.last_login_at,
    }


# â”€â”€ CHECK A TRANSACTION â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@app.post("/transactions/check", tags=["transactions"])
def check_transaction(
    request: TransactionCheckRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Submit a transaction for compliance checking using:
    - RBI/PMLA rule engine
    - XGBoost fraud detection
    - SHAP explainability
    """

    # â”€â”€ SAVE TRANSACTION TO DATABASE â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    tx = Transaction(
        sender_account=request.sender_account,
        receiver_account=request.receiver_account,
        amount=request.amount,
        transaction_type=request.transaction_type,
        hour_of_day=request.hour_of_day,
        tx_count_7d=request.tx_count_7d,
        kyc_verified=request.kyc_verified,
        status="pending",
    )

    db.add(tx)
    try:
        db.flush()
    except Exception as exc:
        db.rollback()
        logger.exception("Transaction could not be persisted before scoring")
        raise HTTPException(
            status_code=503,
            detail="Transaction could not be accepted because the database is unavailable.",
        ) from exc

    # â”€â”€ PREPARE DATA FOR ML PIPELINE â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    tx_data = {
        "amount": request.amount,
        "hour_of_day": request.hour_of_day,
        "tx_count_7d": request.tx_count_7d,
        "kyc_verified": request.kyc_verified,
    }

    # â”€â”€ RUN ML + RULE ENGINE PIPELINE â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    try:
        result = analyze_transaction(tx_data)
        if not isinstance(result, dict):
            raise RuntimeError("ML pipeline returned an invalid response.")
        required_fields = {
            "risk_level",
            "ml_probability",
            "flagged",
            "rule_violations",
            "shap_explanation",
            "summary",
        }
        if not required_fields.issubset(result):
            raise RuntimeError("ML pipeline response is missing required fields.")
        if result["risk_level"] not in {"HIGH", "MEDIUM", "LOW"}:
            raise RuntimeError("ML pipeline returned an unsupported risk level.")
        probability = result["ml_probability"]
        if (
            isinstance(probability, bool)
            or not isinstance(probability, (int, float))
            or not 0 <= probability <= 1
        ):
            raise RuntimeError("ML pipeline returned an invalid risk probability.")
        if not isinstance(result["flagged"], bool):
            raise RuntimeError("ML pipeline returned an invalid flagged value.")
        if not isinstance(result["rule_violations"], list) or not all(
            isinstance(item, dict) for item in result["rule_violations"]
        ):
            raise RuntimeError("ML pipeline returned invalid rule findings.")
        if not isinstance(result["shap_explanation"], list) or not all(
            isinstance(item, dict) for item in result["shap_explanation"]
        ):
            raise RuntimeError("ML pipeline returned invalid SHAP explanations.")
        if not isinstance(result["summary"], str):
            raise RuntimeError("ML pipeline returned an invalid summary.")
        expected_flagged = (
            result["risk_level"] in {"HIGH", "MEDIUM"}
            or bool(result["rule_violations"])
        )
        if result["flagged"] != expected_flagged:
            raise RuntimeError("ML pipeline returned an inconsistent flagged value.")
    except Exception as exc:
        db.rollback()
        logger.exception("Transaction inference failed; transaction was rolled back")
        raise HTTPException(
            status_code=503,
            detail="Transaction could not be scored because the risk engine is unavailable.",
        ) from exc

        # â”€â”€ EXTRACT RESULTS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    is_flagged = result.get("flagged", False)
    risk_level = result.get("risk_level", "low")
    risk_score = result.get("ml_probability", 0.0)

    violations = result.get("rule_violations", [])
    shap_explanation = result.get("shap_explanation", {})
    ai_alert = result.get("summary", "No alert generated.")
    # â”€â”€ UPDATE TRANSACTION â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    tx.status = "flagged" if is_flagged else "clean"
    tx.risk_score = risk_score
    tx.checked_at = datetime.utcnow()

    # â”€â”€ CREATE ALERT IF FLAGGED â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    alert = None

    if is_flagged:

        violation_type = (
            violations[0]["rule_name"]
            if violations else
            "ML Fraud Detection"
        )

        regulation_cited = (
            violations[0].get("regulation_source")
            if violations else
            "AI Risk Engine"
        )

        alert = Alert(
            transaction_id=tx.id,
            risk_level=result["risk_level"].lower(),
            violation_type=violation_type,
            regulation_cited=regulation_cited,
            ai_explanation=ai_alert,
            shap_features_json=json.dumps(safe_json(shap_explanation)),
            status="open",
        )

        db.add(alert)

    # â”€â”€ SAVE CHANGES â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    try:
        db.commit()
        if alert:
            db.refresh(alert)
    except Exception as exc:
        db.rollback()
        logger.exception("Transaction result could not be committed")
        raise HTTPException(
            status_code=503,
            detail="Transaction result could not be saved. Please retry safely.",
        ) from exc
    logger.info(
    "Transaction %s completed | Flagged=%s",
    tx.id,
    is_flagged,
    )


    # â”€â”€ RETURN RESPONSE â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    return {
        "transaction_id": tx.id,
        "flagged": is_flagged,
        "risk_level": risk_level,
        "risk_score": risk_score,
        "violations": violations,
        "shap_explanation": shap_explanation,
        "alert_id": alert.id if alert else None,
        "message": (
            "Transaction flagged and alert created."
            if is_flagged else
            "Transaction appears clean."
        ),
    }

# â”€â”€ GET ALL ALERTS â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@app.get("/alerts", tags=["alerts"])
def list_alerts(
    status: str = None,
    risk_level: str = None,
    limit: int = 50,
    offset: int = 0,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get all alerts. Any logged-in user can call this.

    Optional filters (add as URL query params):
        ?status=open           â†’ only open alerts
        ?risk_level=high       â†’ only high-risk alerts
        ?status=open&risk_level=high  â†’ both filters

    Pagination:
        ?limit=20&offset=0     â†’ first 20 alerts
        ?limit=20&offset=20    â†’ next 20 alerts

    Try it in /docs:
        GET /alerts
        GET /alerts?status=open
        GET /alerts?risk_level=high
    """
    query = db.query(Alert)
    if status:
        query = query.filter(Alert.status == status)
    if risk_level:
        query = query.filter(Alert.risk_level == risk_level)

    total = query.count()
    limit = max(1, min(limit, 200))
    offset = max(0, offset)
    alerts = query.order_by(Alert.created_at.desc()).offset(offset).limit(limit).all()

    return {
        "total": total,
        "alerts": [
            {
                "id": a.id,
                "transaction_id": a.transaction_id,
                "risk_level": a.risk_level,
                "violation_type": a.violation_type,
                "regulation_cited": a.regulation_cited,
                "status": a.status,
                "created_at": a.created_at.isoformat(),
                "resolved_at": a.resolved_at.isoformat() if a.resolved_at else None,
            }
            for a in alerts
        ],
    }


# â”€â”€ GET ONE ALERT (full details) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@app.get("/alerts/{alert_id}", tags=["alerts"])
def get_alert(
    alert_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Get full details of one alert including the AI explanation,
    SHAP features, and the transaction that triggered it.

    This is what the Alert Detail page calls.

    Try it in /docs:
        GET /alerts/{alert_id}
    Replace {alert_id} with a real ID from GET /alerts.
    """
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found.")

    tx = db.query(Transaction).filter(Transaction.id == alert.transaction_id).first()

    return {
        "id": alert.id,
        "risk_level": alert.risk_level,
        "violation_type": alert.violation_type,
        "regulation_cited": alert.regulation_cited,
        "ai_explanation": alert.ai_explanation,
        "shap_features": alert.shap_features_json,
        "status": alert.status,
        "resolution_notes": alert.resolution_notes,
        "created_at": alert.created_at.isoformat(),
        "transaction": {
            "id": tx.id,
            "sender_account": tx.sender_account,
            "receiver_account": tx.receiver_account,
            "amount": tx.amount,
            "hour_of_day": tx.hour_of_day,
            "tx_count_7d": tx.tx_count_7d,
            "kyc_verified": tx.kyc_verified,
            "risk_score": tx.risk_score,
        } if tx else None,
    }


# â”€â”€ RESOLVE AN ALERT â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@app.put("/alerts/{alert_id}/resolve", tags=["alerts"])
def resolve_alert(
    alert_id: str,
    body: AlertResolveRequest,
    # require_roles means ONLY officer or admin can call this route
    current_user: User = Depends(require_roles(["officer", "admin"])),
    db: Session = Depends(get_db),
):
    """
    Mark an alert as resolved.
    ONLY officers and admins can do this (analysts get 403 Forbidden).
    Also writes to the audit log.

    Try it in /docs:
        First log in using a provisioned officer or administrator account.
        Then: PUT /alerts/{alert_id}/resolve
        Body: {"notes": "Verified with customer. Legitimate payment."}
    """
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found.")
    # Compare-and-set the lifecycle state in the database so two officers
    # cannot both resolve the same alert from stale ORM snapshots.
    resolved_at = datetime.utcnow()
    changed = (
        db.query(Alert)
        .filter(Alert.id == alert_id, Alert.status.in_(["open", "escalated"]))
        .update(
            {
                Alert.status: "resolved",
                Alert.resolved_by: current_user.id,
                Alert.resolved_at: resolved_at,
                Alert.resolution_notes: body.notes,
            },
            synchronize_session=False,
        )
    )
    if changed != 1:
        current_status = db.query(Alert.status).filter(Alert.id == alert_id).scalar()
        if current_status is None:
            raise HTTPException(status_code=404, detail="Alert not found.")
        if current_status == "resolved":
            raise HTTPException(status_code=400, detail="Alert is already resolved.")
        raise HTTPException(status_code=409, detail="Alert state changed. Refresh before retrying.")

    write_audit_log(
        db,
        action="alert_resolved",
        detail=f"Alert {alert_id} resolved by {current_user.email}. Notes: {body.notes}",
        user_id=current_user.id,
    )
    try:
        db.commit()
    except Exception as exc:
        db.rollback()
        logger.exception("Alert resolution and audit log could not be committed")
        raise HTTPException(
            status_code=503,
            detail="Alert resolution could not be saved. Please retry safely.",
        ) from exc

    return {"message": "Alert resolved.", "alert_id": alert_id}


# â”€â”€ ESCALATE AN ALERT â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@app.put("/alerts/{alert_id}/escalate", tags=["alerts"])
def escalate_alert(
    alert_id: str,
    current_user: User = Depends(require_roles(["officer", "admin"])),
    db: Session = Depends(get_db),
):
    """Mark an alert as escalated for senior review."""
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found.")

    # Compare-and-set prevents duplicate or conflicting escalations when
    # multiple officers act on the same alert concurrently.
    changed = (
        db.query(Alert)
        .filter(Alert.id == alert_id, Alert.status == "open")
        .update({Alert.status: "escalated"}, synchronize_session=False)
    )
    if changed != 1:
        current_status = db.query(Alert.status).filter(Alert.id == alert_id).scalar()
        if current_status is None:
            raise HTTPException(status_code=404, detail="Alert not found.")
        raise HTTPException(status_code=400, detail="Only open alerts can be escalated.")

    write_audit_log(db, "alert_escalated", f"Alert {alert_id} escalated", user_id=current_user.id)
    try:
        db.commit()
    except Exception as exc:
        db.rollback()
        logger.exception("Alert escalation and audit log could not be committed")
        raise HTTPException(
            status_code=503,
            detail="Alert escalation could not be saved. Please retry safely.",
        ) from exc
    return {"message": "Alert escalated.", "alert_id": alert_id}


# â”€â”€ DASHBOARD SUMMARY â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@app.get("/dashboard/summary", tags=["dashboard"])
def dashboard_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Returns the 4 numbers shown on the dashboard summary cards:
        - alerts_today     â†’ how many alerts were created today
        - high_risk_open   â†’ how many high-risk alerts are still open
        - resolved_week    â†’ how many alerts were resolved this week
        - total_open       â†’ total open alerts right now

    The frontend calls this to populate the 4 stat cards at the top.
    """
    today = datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
    week_ago = datetime.utcnow() - timedelta(days=7)

    try:
        # Keep the existing response field for frontend compatibility, but
        # report degraded status when the actual inference path is unavailable.
        ml_status = "operational"
        try:
            ml_health()
        except HTTPException:
            ml_status = "degraded"

        return {
            "alerts_today": db.query(Alert).filter(Alert.created_at >= today).count(),
            "high_risk_open": db.query(Alert).filter(
                Alert.risk_level == "high",
                Alert.status == "open",
            ).count(),
            "resolved_week": db.query(Alert).filter(
                Alert.status == "resolved",
                Alert.resolved_at >= week_ago,
            ).count(),
            "total_open": db.query(Alert).filter(Alert.status == "open").count(),
            "system_status": ml_status,
        }
    except Exception as exc:
        logger.exception("Dashboard summary could not be assembled")
        raise HTTPException(
            status_code=503,
            detail="Dashboard summary is temporarily unavailable.",
        ) from exc


# â”€â”€ CREATE USER (admin only) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@app.post("/users", tags=["admin"], status_code=201)
def create_user(
    body: CreateUserRequest,
    current_user: User = Depends(require_roles(["admin"])),
    db: Session = Depends(get_db),
):
    """
    Create a new user account. ONLY admins can do this.

    Try it in /docs:
        Log in using a provisioned administrator account.
        POST /users
        Body: {"email": "john@company.com", "password": "<unique password, 12+ chars>", "role": "analyst"}
    """
    if db.query(User).filter(User.email == body.email).first():
        raise HTTPException(status_code=400, detail="Email already exists.")
    if body.role not in ["analyst", "officer", "admin"]:
        raise HTTPException(status_code=400, detail="Role must be: analyst, officer, or admin.")

    new_user = User(
        email=body.email,
        hashed_password=hash_password(body.password),
        role=body.role,
    )
    db.add(new_user)
    write_audit_log(
        db, "user_created",
        f"User {body.email} created with role {body.role}",
        user_id=current_user.id,
    )
    try:
        db.commit()
        db.refresh(new_user)
    except Exception as exc:
        db.rollback()
        logger.exception("User creation and audit log could not be committed")
        raise HTTPException(
            status_code=503,
            detail="User account could not be created. Please retry safely.",
        ) from exc

    return {
        "message": "User created.",
        "user_id": new_user.id,
        "email": new_user.email,
        "role": new_user.role,
    }


# â”€â”€ LIST ALL USERS (admin only) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@app.get("/users", tags=["admin"])
def list_users(
    current_user: User = Depends(require_roles(["admin"])),
    db: Session = Depends(get_db),
):
    """Get all users. ONLY admins can do this."""
    users = db.query(User).all()
    return [
        {
            "id": u.id,
            "email": u.email,
            "role": u.role,
            "is_active": u.is_active,
            "created_at": u.created_at.isoformat(),
            "last_login_at": u.last_login_at.isoformat() if u.last_login_at else None,
        }
        for u in users
    ]


# â”€â”€ DEACTIVATE USER (admin only) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@app.put("/users/{user_id}/deactivate", tags=["admin"])
def deactivate_user(
    user_id: str,
    current_user: User = Depends(require_roles(["admin"])),
    db: Session = Depends(get_db),
):
    """Deactivate a user account. ONLY admins can do this."""
    if user_id == current_user.id:
        raise HTTPException(status_code=400, detail="Cannot deactivate your own account.")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")

    if not user.is_active:
        raise HTTPException(status_code=400, detail="User is already deactivated.")
    user_email = user.email
    user.is_active = False
    write_audit_log(
        db,
        "user_deactivated",
        f"User {user_email} deactivated",
        user_id=current_user.id,
    )
    try:
        db.commit()
    except Exception as exc:
        db.rollback()
        logger.exception("User deactivation and audit log could not be committed")
        raise HTTPException(
            status_code=503,
            detail="User account could not be deactivated. Please retry safely.",
        ) from exc
    return {"message": f"User {user_email} deactivated."}


# â”€â”€ AUDIT LOGS (admin only) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@app.get("/audit-logs", tags=["admin"])
def get_audit_logs(
    limit: int = 100,
    action_filter: str = None,
    current_user: User = Depends(require_roles(["admin"])),
    db: Session = Depends(get_db),
):
    """Get audit logs. ONLY admins can do this."""
    query = db.query(AuditLog)
    if action_filter:
        query = query.filter(AuditLog.action == action_filter)

    limit = max(1, min(limit, 500))
    logs = query.order_by(AuditLog.timestamp.desc()).limit(limit).all()
    return [
        {
            "id": l.id,
            "user_id": l.user_id,
            "action": l.action,
            "detail": l.detail,
            "ip_address": l.ip_address,
            "timestamp": l.timestamp.isoformat(),
        }
        for l in logs
    ]


# â”€â”€ CHATBOT (stub â€” Person 2 fills this in later) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
@app.post("/chatbot/ask", tags=["chatbot"])
def chatbot_ask(
    body: ChatbotRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    from ml.chatbot import answer_question

    try:
        return answer_question(body.question)
    except Exception as exc:
        logger.exception("Compliance chatbot retrieval failed")
        raise HTTPException(
            status_code=503,
            detail="The regulation assistant is temporarily unavailable.",
        ) from exc


# â”€â”€ START THE SERVER (when running this file directly) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
if __name__ == "__main__":
    import uvicorn
    logger.info("Starting ComplianceIQ server...")
    logger.info("API docs: http://localhost:8000/docs")
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

